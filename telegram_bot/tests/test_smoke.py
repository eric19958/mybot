from tgbot.config import get_settings


def test_settings_loads(monkeypatch):
    monkeypatch.setenv("BOT_TOKEN", "test-token")
    s = get_settings()
    assert s.bot_token == "test-token"
