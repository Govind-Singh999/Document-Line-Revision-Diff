import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

def example(): return json.loads(Path('examples/input.json').read_text(encoding='utf-8'))

class Tests(unittest.TestCase):
    def test_replace(self):
        self.assertEqual(analyze(example())['changes'][0],{'kind':'replace','before':[1,2],'after':[1,2]})
    def test_insert(self):
        self.assertEqual(analyze(example())['changes'][1]['kind'],'insert')
    def test_counts(self):
        self.assertEqual(analyze(example())['added'],2)
    def test_delete(self):
        self.assertEqual(analyze({'before':['x'],'after':[]})['removed'],1)
    def test_same(self):
        self.assertEqual(analyze({'before':['x'],'after':['x']})['changes'],[])
    def test_empty(self):
        self.assertEqual(analyze({'before':[],'after':[]})['unchanged'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze({'before':[1],'after':[]})
    def test_limit(self):
        with self.assertRaises(ValueError): analyze({'before':['x']*501,'after':[]})
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,encoding='utf-8',env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text(encoding='utf-8')))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
