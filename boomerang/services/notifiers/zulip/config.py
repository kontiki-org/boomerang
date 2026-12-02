# Zulip notifier configuration: bot, endpoints, and the optional sentinel.
#
# Example (all fields):
#
# app:
#   zulip:
#     api_key: ""
#     bot_email: ""
#     site_url: ""
#     degraded_after_failures: 3
#     category_icons: {}
#   endpoints: {}
#   sentinel:
#     state_path: null
#     watchdogs: {}

from pydantic import BaseModel, ConfigDict, Field

from boomerang.services.notifiers.common.config import NotifierAppConfig


class ZulipConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    api_key: str = ""
    bot_email: str = ""
    site_url: str = ""
    degraded_after_failures: int = 3
    category_icons: dict[str, str] = Field(default_factory=dict)


class ZulipAppConfig(NotifierAppConfig):
    zulip: ZulipConfig = Field(default_factory=ZulipConfig)


class ZulipNotifierConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    app: ZulipAppConfig = Field(default_factory=ZulipAppConfig)
