import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestReflectiveWriter(unittest.TestCase):
    def test_imports(self):
        import reflective_writer
        self.assertTrue(hasattr(reflective_writer, 'generate_draft'))
        self.assertTrue(hasattr(reflective_writer, 'critique_draft'))
        self.assertTrue(hasattr(reflective_writer, 'rewrite_draft'))

if __name__ == '__main__':
    unittest.main()
