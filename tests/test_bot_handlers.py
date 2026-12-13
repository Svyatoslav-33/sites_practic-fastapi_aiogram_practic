import pytest

from app.bot.handlers.start import help_command, start_command


class FakeMessage:
    def __init__(self):
        self.answer_text = None

    async def answer(self, text):
        self.answer_text = text


@pytest.mark.asyncio
async def test_bot_start_command():
    message = FakeMessage()

    await start_command(message)

    assert "магазина" in message.answer_text


@pytest.mark.asyncio
async def test_bot_help_command():
    message = FakeMessage()

    await help_command(message)

    assert "/start" in message.answer_text
    assert "/help" in message.answer_text
