import unittest
from dataset_weight_concentration import run
fixture = {'weights': [2, 0, 2]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'size': 3, 'positive': 2, 'effective_size': 2.0, 'largest_share': 0.5})
    
    def test_zero_weight_does_not_invent_effective_sample_size(self):
        self.assertIsNone(run({"weights":[0,0]})["effective_size"])
