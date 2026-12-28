import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import bot


class AccessCommandTests(unittest.IsolatedAsyncioTestCase):
    async def test_notifies_remaining_admins_when_one_notification_fails(self):
        user = SimpleNamespace(id=42, full_name="Test User", username=None)
        message = SimpleNamespace(reply_text=AsyncMock())
        update = SimpleNamespace(effective_user=user, effective_message=message)
        sent_messages = []

        async def send_message(chat_id, text):
            if chat_id == 101:
                raise RuntimeError("admin unavailable")
            sent_messages.append((chat_id, text))

        context = SimpleNamespace(bot=SimpleNamespace(send_message=AsyncMock(side_effect=send_message)))

        with patch.object(bot, "ADMIN_IDS", {101, 202}), patch.object(bot.log, "exception"):
            await bot.access_cmd(update, context)

        self.assertEqual({call.args[0] for call in context.bot.send_message.await_args_list}, {101, 202})
        self.assertEqual(len(sent_messages), 1)
        self.assertEqual(sent_messages[0][0], 202)
        self.assertIn("Test User (no username) (Telegram ID: 42)", sent_messages[0][1])
        message.reply_text.assert_awaited_once_with(
            "Your request was sent to the administrator for review."
        )

    async def test_reports_unconfigured_requests_without_notifying_admins(self):
        message = SimpleNamespace(reply_text=AsyncMock())
        update = SimpleNamespace(
            effective_user=SimpleNamespace(id=42, full_name="Test User", username="test"),
            effective_message=message,
        )
        send_message = AsyncMock()
        context = SimpleNamespace(bot=SimpleNamespace(send_message=send_message))

        with patch.object(bot, "ADMIN_IDS", set()):
            await bot.access_cmd(update, context)

        send_message.assert_not_awaited()
        message.reply_text.assert_awaited_once_with(
            "Access requests are not configured yet. Please contact the group administrator."
        )


if __name__ == "__main__":
    unittest.main()
