# tests/test_observability.py
import unittest
from observability import set_correlation_id, get_correlation_id

class TestObservability(unittest.TestCase):

    def test_correlation_id(self):
        set_correlation_id("test-cid")
        self.assertEqual(get_correlation_id(), "test-cid")

if __name__ == "__main__":
    unittest.main()

