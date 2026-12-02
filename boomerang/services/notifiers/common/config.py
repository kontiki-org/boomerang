# Shared notifier app configuration: endpoints and the optional sentinel.
# Each notifier app model adds its own channel block.
#
# Example (all fields):
#
# endpoints: {}
# sentinel:
#   state_path: null
#   watchdogs: {}
#
# A non-empty watchdogs map requires state_path:
#
# sentinel:
#   state_path: /var/lib/boomerang/sentinel-state.json
#   watchdogs:
#     prod:
#       token: "change-me"
#       timeout_seconds: 180
#       endpoint_key: ops_alerts

from pydantic import BaseModel, ConfigDict, Field, model_validator


class WatchdogSpec(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    token: str
    timeout_seconds: int
    endpoint_key: str


class SentinelConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    state_path: str | None = None
    watchdogs: dict[str, WatchdogSpec] = Field(default_factory=dict)

    @model_validator(mode="after")
    def require_state_path(self):
        if self.watchdogs and not self.state_path:
            raise ValueError(
                "Invalid app.sentinel configuration: sentinel state path is required."
            )
        return self


class NotifierAppConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    endpoints: dict[str, dict[str, str]] = Field(default_factory=dict)
    sentinel: SentinelConfig = Field(default_factory=SentinelConfig)
