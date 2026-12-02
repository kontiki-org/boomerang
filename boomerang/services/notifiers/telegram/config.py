# Telegram notifier configuration: bot, endpoints, and the optional sentinel.
#
# Example (all fields):
#
# app:
#   telegram:
#     bot_token: ""
#     api_base_url: https://api.telegram.org
#     degraded_after_failures: 3
#     category_icons: {}
#   endpoints: {}
#   sentinel:
#     state_path: null
#     watchdogs: {}

from pydantic import BaseModel, ConfigDict, Field

from boomerang.services.notifiers.common.config import NotifierAppConfig


class TelegramConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    bot_token: str = ""
    api_base_url: str = "https://api.telegram.org"
    degraded_after_failures: int = 3
    category_icons: dict[str, str] = Field(default_factory=dict)


class TelegramAppConfig(NotifierAppConfig):
    telegram: TelegramConfig = Field(default_factory=TelegramConfig)


class TelegramNotifierConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    app: TelegramAppConfig = Field(default_factory=TelegramAppConfig)
