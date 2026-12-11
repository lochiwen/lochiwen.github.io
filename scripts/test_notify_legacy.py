import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import notify_legacy as notify
import resume_sync as sync
from test_resume_sync import PDF, NEW

class NotificationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        path=self.root/sync.PRIMARY;path.parent.mkdir();path.write_bytes(PDF)

    @patch.object(notify,'api')
    @patch.object(notify,'verify')
    def test_no_pdf_change_needs_no_token_or_dispatch(self, verify, api):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(notify.notify(self.root)['status'],'already_current')
        api.assert_not_called()

    @patch.object(notify,'api')
    @patch.object(notify,'verify')
    def test_missing_token_fails_without_dispatch(self, verify, api):
        with patch.dict(os.environ, {}, clear=True), self.assertRaisesRegex(RuntimeError,'Missing repository secret'):
            notify.notify(self.root,force=True)
        api.assert_not_called()

    @patch.object(notify,'api',side_effect=[{'workflow_run_id':123},{'status':'completed','conclusion':'success'}])
    @patch.object(notify,'verify',side_effect=[None,ValueError('old PDF'),None])
    def test_changed_pdf_dispatches_exact_hash_then_verifies_public(self, verify, api):
        with patch.dict(os.environ,{notify.SECRET:'isolated-test-value'}):
            result=notify.notify(self.root,attempts=1)
        self.assertEqual(result['status'],'verified')
        self.assertEqual(api.call_args_list[0].args[2],{'ref':'main','inputs':{'source_sha256':sync.digest(PDF)}})
        self.assertEqual(verify.call_args_list[-1].args,('legacy',sync.digest(PDF)))

    @patch.object(notify,'api',side_effect=[{'workflow_run_id':123},{'status':'completed','conclusion':'failure'}])
    @patch.object(notify,'verify')
    def test_failed_legacy_run_is_not_success(self, verify, api):
        with patch.dict(os.environ,{notify.SECRET:'isolated-test-value'}),self.assertRaisesRegex(RuntimeError,'did not succeed'):
            notify.notify(self.root,force=True,attempts=1)

    @patch.object(notify,'api',side_effect=[{'workflow_run_id':123},{'status':'completed','conclusion':'success'}])
    @patch.object(notify,'verify',side_effect=[None,ValueError('wrong public hash')])
    def test_successful_run_with_wrong_download_is_failure(self, verify, api):
        with patch.dict(os.environ,{notify.SECRET:'isolated-test-value'}),self.assertRaises(ValueError):
            notify.notify(self.root,force=True,attempts=1)

    def test_stale_notification_preserves_existing_legacy_files(self):
        for path in sync.ALIASES:
            (self.root/path).write_bytes(PDF)
        with patch.object(sync,'public_source',return_value=NEW),self.assertRaisesRegex(ValueError,'requested'):
            sync.prepare(self.root,'legacy',sync.digest(PDF))
        self.assertTrue(all((self.root/path).read_bytes()==PDF for path in sync.ALIASES))

if __name__=='__main__':
    unittest.main()
