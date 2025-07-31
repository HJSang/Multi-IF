import unittest
from metrics import ignore_thinking_trajectory


class TestIgnoreThinkingTrajectory(unittest.TestCase):
    """Test cases for the ignore_thinking_trajectory function."""

    def test_no_thinking_segments(self):
        """Test response with no thinking segments."""
        response = "This is a simple response without any thinking."
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "This is a simple response without any thinking.")

    def test_single_thinking_segment(self):
        """Test response with a single thinking segment."""
        response = "Let me think about this.<think>I need to consider the options carefully.</think>Here is my answer."
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "Let me think about this.Here is my answer.")

    def test_multiple_thinking_segments(self):
        """Test response with multiple thinking segments."""
        response = "First part.<think>Initial thoughts</think>Second part.<think>More analysis</think>Final answer."
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "First part.Second part.Final answer.")

    def test_empty_thinking_segment(self):
        """Test thinking segment with no content."""
        response = "Before.<think></think>After."
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "Before.After.")

    def test_thinking_segment_at_beginning(self):
        """Test thinking segment at the beginning of the response."""
        response = "<think>Initial thoughts</think>This is the main response."
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "This is the main response.")

    def test_only_thinking_segments(self):
        """Test response that contains only thinking segments."""
        response = "<think>Only thinking content</think>"
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "")

    def test_empty_response(self):
        """Test empty response string."""
        response = ""
        result = ignore_thinking_trajectory(response)
        self.assertEqual(result, "")


    def test_case_sensitive_thinking_tags(self):
        """Test that thinking tags are case sensitive."""
        response = "Text.<THINK>Uppercase tag</THINK>More text.<Think>Mixed case</Think>"
        result = ignore_thinking_trajectory(response)
        # Only lowercase <think> tags should be removed
        self.assertEqual(result, "Text.<THINK>Uppercase tag</THINK>More text.<Think>Mixed case</Think>")


if __name__ == '__main__':
    unittest.main() 