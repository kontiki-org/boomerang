<img src="./assets/boomerang_logo.png" width="500">

Boomerang is an alerting engine on [Kontiki](https://github.com/kontiki-org/kontiki).
A producer emits a `NormalizedAlert`. Subscription and the alert engine match YAML rules and emit a `NotificationRequest` per channel endpoint. A notifier delivers it.

```text
Producer → NormalizedAlert → subscription + alert-engine → NotificationRequest → notifier
```

This repository requires Kontiki `>=2.6.0,<3.0.0`. LavinMQ ≥ 2.11 is the reference broker. RabbitMQ ≥ 4.3 runs the same declarations. Who gets notified is `app.subscriptions` and the notifier’s `app.endpoints`.


## Services

| Service | Image | Package |
|---------|--------|---------|
| [Subscription](boomerang/services/subscription/README.md) | `ghcr.io/kontiki-org/boomerang-subscription:1.1.0` | `boomerang-subscription` |
| [Alert engine](boomerang/services/alert_engine/README.md) | `ghcr.io/kontiki-org/boomerang-alert-engine:1.0.0` | `boomerang-alert-engine` |
| [Email](boomerang/services/notifiers/email/README.md) | `ghcr.io/kontiki-org/boomerang-email-notifier:1.1.0` | `boomerang-email-notifier` |
| [Telegram](boomerang/services/notifiers/telegram/README.md) | `ghcr.io/kontiki-org/boomerang-telegram-notifier:1.1.0` | `boomerang-telegram-notifier` |
| [ntfy](boomerang/services/notifiers/ntfy/README.md) | `ghcr.io/kontiki-org/boomerang-ntfy-notifier:1.1.0` | `boomerang-ntfy-notifier` |
| [Zulip](boomerang/services/notifiers/zulip/README.md) | `ghcr.io/kontiki-org/boomerang-zulip-notifier:1.1.0` | `boomerang-zulip-notifier` |

The package version is the image tag. Install one service per environment.

| Images | Kontiki |
|--------|---------|
| `1.1.0` — subscription, email-notifier, telegram-notifier, ntfy-notifier, zulip-notifier | `>=2.6.0,<3.0.0` |
| `1.0.0` — subscription, alert-engine, email-notifier, telegram-notifier, ntfy-notifier ; zulip-notifier `1.0.1` | `>=2.0.0,<3.0.0` |

## Contracts

Producers and notifiers share [`boomerang-contracts`](packages/boomerang-contracts/README.md) (`2.0.0`):

```bash
pip install boomerang-contracts
```

## Docs

Each service README above lists every `app.*` key. [Contributing](CONTRIBUTING.md) · [License](LICENSE) Apache-2.0
