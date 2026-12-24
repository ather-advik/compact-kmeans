import unittest
from src.kmeans import fit
class KMeans(unittest.TestCase):
 def test_two_groups(self):
  c,l,i=fit([(0.,0.),(.1,0.),(9.9,10.),(10.,10.)],2)
  self.assertEqual(len(c),2); self.assertLess(i,.03); self.assertEqual(l[0],l[1]); self.assertNotEqual(l[0],l[2])
 def test_invalid_k(self):
  with self.assertRaises(ValueError): fit([(1.,)],2)
 def test_dimension(self):
  with self.assertRaises(ValueError): fit([(1.,),(1.,2.)],1)
 def test_repeatable(self): self.assertEqual(fit([(0.,),(2.,),(10.,)],2),fit([(0.,),(2.,),(10.,)],2))
 def test_empty_cluster_guard(self): self.assertEqual(len(fit([(0.,),(0.,),(0.,)],2)[0]),2)
if __name__=='__main__': unittest.main()
