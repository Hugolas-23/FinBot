from src.config import get_settings

def test_settings_le_variaveis_do_ambiente(monkeypatch):
    monkeypatch.setenv("TELEGRAM_TOKEN", "bcd")
    monkeypatch.setenv("TELEGRAM_USER_ID", "123")
    monkeypatch.setenv("GROQ_API_KEY", "def")
    get_settings.cache_clear()
    settings = get_settings()
    assert settings.telegram_token == "bcd"
    assert settings.telegram_user_id == 123
    assert settings.groq_api_key == "def"