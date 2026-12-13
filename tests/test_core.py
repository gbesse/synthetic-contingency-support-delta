import unittest
from synthetic_contingency_support_delta import run
fixture = {'reference': [['a', 'x'], ['a', 'x'], ['b', 'y']], 'synthetic': [['a', 'x'], ['b', 'x']]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'missing_pairs': [['b', 'y']], 'added_pairs': [['b', 'x']], 'changed_common_counts': [{'pair': ['a', 'x'], 'reference': 2, 'synthetic': 1}]})
    
    def test_equal_marginals_can_hide_changed_pairs(self):
        r = run({"reference":[["a","x"],["b","y"]],"synthetic":[["a","y"],["b","x"]]})
        self.assertEqual(len(r["missing_pairs"]),2)
