import unittest
from exfil_path_simulator import analyze
class TestSimulator(unittest.TestCase):
    def test_paths(self):
        r=analyze([{'name':'a','capabilities':['read_secret']},{'name':'b','capabilities':['http_post']}])
        self.assertEqual(len(r['paths']),1)
        self.assertEqual(r['paths'][0]['severity'],'high')
if __name__=='__main__': unittest.main()
