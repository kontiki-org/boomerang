# ntfy notifier configuration: server, endpoints, and the optional sentinel.
#
# Example (all fields):
#
# app:
#   ntfy:
#     token: ""
#     server_url: https://ntfy.sh
#     degraded_after_failures: 3
#     category_icons: {}
#   endpoints: {}
#   sentinel:
#     state_path: null
#     watchdogs: {}

from pydantic import BaseModel, ConfigDict, Field

from boomerang.services.notifiers.common.config import NotifierAppConfig


class NtfyConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    token: str = ""
    server_url: str = "https://ntfy.sh"
    degraded_after_failures: int = 3
    category_icons: dict[str, str] = Field(default_factory=dict)


class NtfyAppConfig(NotifierAppConfig):
    ntfy: NtfyConfig = Field(default_factory=NtfyConfig)


class NtfyNotifierConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    app: NtfyAppConfig = Field(default_factory=NtfyAppConfig)
