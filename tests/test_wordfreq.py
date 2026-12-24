import unittest
from wordfreq import frequencies
class T(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(frequencies("Cat cat dog")["cat"],2)
    def test_stopwords(self):
        self.assertNotIn("the",frequencies("the cat",stopwords=True))
if __name__=="__main__": unittest.main()
