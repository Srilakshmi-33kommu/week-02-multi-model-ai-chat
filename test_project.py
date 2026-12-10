import asyncio
import os
import unittest
from unittest.mock import patch

from providers import (
    get_provider, ProviderError, normalize_response,
    OpenAIProvider, GeminiProvider
)
from chat_manager import Conversation
from streaming import collect_stream

class ProviderTests(unittest.TestCase):
    def test_valid_text(self):
        self.assertEqual(normalize_response(get_provider("mock").send("hello")), "Mock response: hello")

    def test_empty_text(self):
        self.assertEqual(normalize_response(get_provider("mock").send("__EMPTY__")), "")

    def test_provider_exception(self):
        with self.assertRaises(ProviderError):
            get_provider("mock").send("__RAISE__")

    def test_unknown_provider_rejected(self):
        with self.assertRaises(ProviderError):
            get_provider("not-a-provider")

    def test_openai_missing_key_local_error(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ProviderError, "OPENAI_API_KEY is missing"):
                OpenAIProvider().validate_config()

    def test_gemini_missing_key_local_error(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ProviderError, "GEMINI_API_KEY is missing"):
                GeminiProvider().validate_config()

    def test_two_conversations_are_independent(self):
        first, second = Conversation(), Conversation()
        first.add("user", "first conversation")
        second.add("user", "second conversation")
        self.assertEqual(len(first.messages), 1)
        self.assertEqual(first.messages[0]["content"], "first conversation")
        self.assertEqual(second.messages[0]["content"], "second conversation")
        self.assertIsNot(first.messages, second.messages)

    def test_stream_combines_three_chunks(self):
        result = asyncio.run(collect_stream(("one", "two", "three")))
        self.assertEqual(result, {"text": "onetwothree", "interrupted": False})

    def test_interrupted_stream(self):
        result = asyncio.run(collect_stream(("one", "two", "three"), interrupt_after=2))
        self.assertEqual(result, {"text": "onetwo", "interrupted": True})

    def test_whitespace_normalization(self):
        self.assertEqual(normalize_response("  hello  "), "hello")

    def test_none_normalization(self):
        self.assertEqual(normalize_response(None), "")

if __name__ == "__main__":
    unittest.main(verbosity=2)
