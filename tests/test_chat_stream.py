import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from app.models.request import ChatRequest
from app.providers.openai_compatible import OpenAICompatibleProvider


def make_chunk(content):
    return SimpleNamespace(choices=[SimpleNamespace(delta=SimpleNamespace(content=content))])


class FakeStream:
    def __init__(self, chunks):
        self._chunks = chunks

    def __aiter__(self):
        return self._gen()

    async def _gen(self):
        for chunk in self._chunks:
            yield chunk


class TestChatStream(unittest.IsolatedAsyncioTestCase):

    async def test_chat_stream_skips_empty_deltas(self):
        provider = OpenAICompatibleProvider(api_key="fake", provider_name="openai")
        provider.client = SimpleNamespace(
            chat=SimpleNamespace(
                completions=SimpleNamespace(
                    create=AsyncMock(
                        return_value=FakeStream(
                            [make_chunk(None), make_chunk("Hel"), make_chunk("lo"), make_chunk(None)]
                        )
                    )
                )
            )
        )

        request = ChatRequest(prompt="hi", model="gpt-4.1-mini")
        pieces = [chunk async for chunk in provider.chat_stream(request)]

        self.assertEqual(pieces, ["Hel", "lo"])


if __name__ == "__main__":
    unittest.main()
