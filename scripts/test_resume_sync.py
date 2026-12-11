import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import resume_sync as sync

PDF = b'%PDF-1.7\n' + b'approved fixture\n' * 100 + b'%%EOF\n'
NEW = b'%PDF-1.7\n' + b'next approved fixture\n' * 100 + b'%%EOF\n'

class ResumeSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in sync.ALIASES:
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(PDF)
        (self.root / 'index.html').write_text('existing redirect or approved home')
        (self.root / 'assets' / 'image.png').write_bytes(b'existing image')

    def test_future_canonical_update_changes_only_alias(self):
        (self.root / sync.PRIMARY).write_bytes(NEW)
        changed, sha = sync.prepare(self.root, 'canonical')
        self.assertEqual(changed, [sync.ALIASES[1]])
        self.assertEqual((self.root / sync.ALIASES[1]).read_bytes(), NEW)
        self.assertEqual(sha, sync.digest(NEW))
        self.assertEqual((self.root / 'index.html').read_text(), 'existing redirect or approved home')

    @patch.object(sync, 'fetch', return_value=NEW)
    def test_legacy_updates_pdf_only_and_noop_is_stable(self, fetch):
        changed, sha = sync.prepare(self.root, 'legacy')
        self.assertEqual(set(changed), set(sync.ALIASES))
        self.assertEqual(sync.prepare(self.root, 'legacy')[0], [])
        for name in sync.ALIASES:
            self.assertEqual((self.root / name).read_bytes(), NEW)
        self.assertEqual((self.root / 'index.html').read_text(), 'existing redirect or approved home')
        self.assertEqual((self.root / 'assets/image.png').read_bytes(), b'existing image')

    def test_bad_or_inconsistent_source_preserves_existing_pdfs(self):
        for responses in ([b'<html>error</html>'], [NEW, PDF], [NEW, NEW, PDF]):
            with patch.object(sync, 'fetch', side_effect=responses), self.assertRaises(ValueError):
                sync.prepare(self.root, 'legacy')
            for name in sync.ALIASES:
                self.assertEqual((self.root / name).read_bytes(), PDF)
            self.assertFalse((self.root / '.resume-sync-state.json').exists())

    @patch.object(sync, 'fetch', side_effect=OSError('network unavailable'))
    def test_network_failure_preserves_files(self, fetch):
        with self.assertRaises(OSError):
            sync.prepare(self.root, 'legacy')
        self.assertEqual((self.root / sync.PRIMARY).read_bytes(), PDF)

    def test_build_preserves_public_assets_excludes_private_tools(self):
        (self.root / 'private.md').write_text('private')
        output = self.root / 'artifact'
        sync.build(self.root, output)
        self.assertFalse((output / 'private.md').exists())
        self.assertEqual((output / 'index.html').read_bytes(), (self.root / 'index.html').read_bytes())
        self.assertEqual((output / 'assets/image.png').read_bytes(), b'existing image')

    def test_public_mismatch_is_failure(self):
        with patch.object(sync, 'fetch', side_effect=[PDF, PDF, PDF, NEW]), self.assertRaises(ValueError):
            sync.verify('legacy', sync.digest(PDF))

    def test_symlink_destination_refused_before_changes(self):
        target = self.root / sync.ALIASES[1]
        target.unlink()
        target.symlink_to(self.root / sync.PRIMARY)
        with patch.object(sync, 'fetch', return_value=NEW), self.assertRaises(ValueError):
            sync.prepare(self.root, 'legacy')
        self.assertEqual((self.root / sync.PRIMARY).read_bytes(), PDF)

if __name__ == '__main__':
    unittest.main()
