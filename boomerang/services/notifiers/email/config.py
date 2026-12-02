# Email notifier configuration: SMTP, endpoints, and the optional sentinel.
#
# Example (all fields):
#
# app:
#   email:
#     smtp:
#       host: localhost
#       port: 25
#       use_starttls: true
#       username: ""
#       password: ""
#     from:
#       address: no-reply@example.org
#     degraded_after_failures: 3
#   endpoints: {}
#   sentinel:
#     state_path: null
#     watchdogs: {}

from pydantic import BaseModel, ConfigDict, Field

from boomerang.services.notifiers.common.config import NotifierAppConfig


class SmtpConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    host: str = "localhost"
    port: int = 25
    use_starttls: bool = True
    username: str = ""
    password: str = ""


class FromConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    address: str = "no-reply@example.org"


class EmailConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, populate_by_name=True)
    smtp: SmtpConfig = Field(default_factory=SmtpConfig)
    from_: FromConfig = Field(default_factory=FromConfig, alias="from")
    degraded_after_failures: int = 3


class EmailAppConfig(NotifierAppConfig):
    email: EmailConfig = Field(default_factory=EmailConfig)


class EmailNotifierConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    app: EmailAppConfig = Field(default_factory=EmailAppConfig)
