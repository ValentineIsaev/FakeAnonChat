from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, SecretStr

ENV_PATH = Path(__file__).parent.parent.parent / '.env'
print(ENV_PATH.exists(), ENV_PATH)

class ConfigBase(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_PATH, extra='ignore')

class BotSettings(ConfigBase):
    BOT_TOKEN: SecretStr = Field()

class SQLiteSettings(ConfigBase):
    DB_URL: str = Field()

sqlite_settings = SQLiteSettings()
bot_settings = BotSettings()
