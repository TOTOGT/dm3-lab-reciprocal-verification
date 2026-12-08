import unittest, tempfile, os, importlib.util, pathlib
p=pathlib.Path(__file__).resolve().parent/"evidence_manifest.py"
s=importlib.util.spec_from_file_location("em",p); em=importlib.util.module_from_spec(s); s.loader.exec_module(em)
class T(unittest.TestCase):
    def mk(self):
        d=tempfile.mkdtemp(); os.makedirs(d+"/a/b"); open(d+"/x.txt","w").write("x"); open(d+"/a/b/y.txt","w").write("y"); return d
    def test_recursive_and_roundtrip(self):
        d=self.mk(); m=d+"/SHA256SUMS"; self.assertEqual(em.build(d,m),2); self.assertEqual(em.verify(d,m),[])
        self.assertIn("a/b/y.txt",open(m).read())
    def test_manifest_excludes_itself_on_rebuild(self):
        d=self.mk(); m=d+"/SHA256SUMS"; em.build(d,m); self.assertEqual(em.build(d,m),2); self.assertEqual(em.verify(d,m),[])
    def test_deterministic(self):
        d=self.mk(); em.build(d,d+"/M1"); a=open(d+"/M1").read(); os.remove(d+"/M1"); em.build(d,d+"/M2"); self.assertEqual(a,open(d+"/M2").read())
    def test_modified_missing_unexpected(self):
        d=self.mk(); m=d+"/M"; em.build(d,m); open(d+"/x.txt","w").write("changed"); os.remove(d+"/a/b/y.txt"); open(d+"/new","w").write("n")
        e=em.verify(d,m); self.assertIn("MODIFIED x.txt",e); self.assertIn("MISSING a/b/y.txt",e); self.assertIn("UNEXPECTED new",e)
    def test_exclude(self):
        d=self.mk(); open(d+"/skip.log","w").write("z"); m=d+"/M"; em.build(d,m,["*.log"]); self.assertNotIn("skip.log",open(m).read()); self.assertEqual(em.verify(d,m,["*.log"]),[])
    def test_symlink_refused(self):
        d=self.mk(); os.symlink(d+"/x.txt",d+"/ln")
        with self.assertRaises(ValueError): em.build(d,d+"/M")
    def test_cli_exit_codes(self):
        d=self.mk(); m=d+"/M"; self.assertEqual(em.main(["build",d,m]),0); self.assertEqual(em.main(["verify",d,m]),0)
        open(d+"/x.txt","w").write("q"); self.assertEqual(em.main(["verify",d,m]),1); self.assertEqual(em.main(["bogus"]),2)
if __name__=="__main__": unittest.main()
