from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import ConfigDict, SecretStr


SYSTEM_PROMPT = (
  "Дословно сохраняй любые подстроки, заключённые в скобки ⟪ и ⟫ и начинающиеся с 'PII:'."
  "Не переводить, не склонять, не нормализовать и не изменять эти подстроки вообще." 
  "Используй только доступные тебе инструменты для выполнения задачи."
)


DEFAULT_MODEL = 'gigachat 2 max'
USER_AVATAR = 'https://robohash.org/panso?set=set4'
AGENT_AVATAR = 'https://robohash.org/quixote'


class Settings(BaseSettings):
  deepseek_model: str = ""
  deepseek_api_key: SecretStr = SecretStr("")
  gigachat_model: str = ""
  gigachat_api_key: str = ""
  yandexgpt_model: str = ""
  yandexgpt_api_key: SecretStr = SecretStr("")
  openrouter_model: str = ""
  openrouter_api_key: SecretStr = SecretStr("")
  google_credentials_file: str = ""
  google_token_file: str = ""


  model_config = SettingsConfigDict(
    env_file='.env',
    env_file_encoding='utf-8',
  )


settings = Settings()
