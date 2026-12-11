import importlib.util,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('compat',Path(__file__).with_name('compatibility.py'));c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
class Checks(unittest.TestCase):
 def test_malformed_download_is_rejected(self):
  for b in [b'<html>Login</html>',b'%PDF-'+b'x'*2000]:
   with self.assertRaises(ValueError):c.pdf(b)
 def test_route_cannot_escape_root(self):
  for path in ['../private.html','https://evil.test/','assets/secret.html']:
   with self.assertRaises(ValueError):c.routes(['index.html',path])
 def test_wrong_hash_does_not_modify_local_pdf(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/'assets').mkdir();old=b'original';(root/c.PRIMARY).write_bytes(old)
   with patch.object(c,'remote_data',side_effect=ValueError('hash mismatch')):
    with self.assertRaises(ValueError):c.prepare(root,'legacy',root/'out')
   self.assertEqual((root/c.PRIMARY).read_bytes(),old)
 def test_one_resume_updates_all_aliases_without_content_copy(self):
  pdf=b'%PDF-1.5\n'+b'x'*1200+b'\n%%EOF\n';m={'version':1,'canonical':c.CANONICAL,'primary_resume':c.PRIMARY,'resume_aliases':c.ALIASES,'resume_sha256':c.digest(pdf),'resume_bytes':len(pdf),'routes':['index.html','libera.html']}
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/'assets').mkdir();(root/'assets/keep.png').write_bytes(b'original image')
   with patch.object(c,'remote_data',return_value=(pdf,m)):changed,_=c.prepare(root,'legacy',root/'out')
   self.assertTrue(all((root/p).read_bytes()==pdf for p in c.ALIASES));self.assertEqual((root/'out/assets/keep.png').read_bytes(),b'original image')
   s=(root/'out/libera.html').read_text();self.assertIn('location.search + location.hash',s);self.assertIn('https://lochiwen.github.io/libera.html',s);self.assertNotIn('<h1',s)
if __name__=='__main__':unittest.main()
