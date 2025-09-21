import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestDebateArena(unittest.TestCase):
    def test_imports(self):
        import debate_arena
        self.assertTrue(hasattr(debate_arena, 'get_agent_response'))
        self.assertTrue(hasattr(debate_arena, 'get_judge_verdict'))

if __name__ == '__main__':
    unittest.main()
