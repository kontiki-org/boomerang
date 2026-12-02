# Subscription service configuration: targeting rules and catalog sources.
#
# Example (all fields):
#
# app:
#   subscriptions: {}
#   alert_connectors: null
#   notification_channels: null

from pydantic import BaseModel, ConfigDict, Field, field_validator

from boomerang.services.subscription.delegates.subscription import (
    ConfiguredSubscription,
)


class SubscriptionAppConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")
    subscriptions: dict[str, ConfiguredSubscription] | None = None
    alert_connectors: list[str] | None = None
    notification_channels: list[str] | None = None

    @field_validator("alert_connectors", "notification_channels", mode="before")
    @classmethod
    def normalize_service_names(cls, value):
        if value is None:
            return None
        names = []
        for entry in value:
            if isinstance(entry, str):
                name = entry.strip()
                if name:
                    names.append(name)
        return names

    @field_validator("subscriptions", mode="before")
    @classmethod
    def reject_empty_rule_names(cls, value):
        if isinstance(value, dict) and any(not str(name).strip() for name in value):
            raise ValueError(
                "Invalid app.subscriptions configuration: empty rule name."
            )
        return value


class SubscriptionConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")
    app: SubscriptionAppConfig = Field(default_factory=SubscriptionAppConfig)
