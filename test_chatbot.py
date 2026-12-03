import unittest

if __package__:
    from .chatbot import normalize, respond
else:
    from chatbot import normalize, respond


class ChatbotTests(unittest.TestCase):
    def test_normalizes_whitespace_and_case(self):
        self.assertEqual(normalize("  HELLO   there "), "hello there")

    def test_greeting(self):
        self.assertIn("Hello", respond("Hey!"))

    def test_hii_greeting(self):
        self.assertIn("Hello", respond("hii"))

    def test_how_are_you(self):
        self.assertIn("doing well", respond("hii how are you"))

    def test_unknown_message_has_fallback(self):
        self.assertIn("didn't understand", respond("Tell me about quantum cats"))

    def test_empty_message_is_handled(self):
        self.assertIn("type a message", respond(" "))


if __name__ == "__main__":
    unittest.main()
