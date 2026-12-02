# Changelog

## [subscription/1.1.0] - 2026-12-02

- Requires Kontiki `>=2.6.0,<3.0.0`.
- `get_recipients_for_alert` takes a `NormalizedAlert`. A payload that does not match returns `INVALID_ARGUMENT`.
- An unknown key under `app` prevents startup.

## [email-notifier/1.1.0], [telegram-notifier/1.1.0], [ntfy-notifier/1.1.0], [zulip-notifier/1.1.0] - 2026-12-02

- Requires Kontiki `>=2.6.0,<3.0.0`.
- The sentinel sweep runs every 10 seconds. `app.sentinel.sweep_seconds` is not a configuration key. `state_path` is required when `watchdogs` is non-empty.
- An unknown key under `app` prevents startup.

## Repository — 2026-11-25

- Example stack and integration tests use LavinMQ 2.11 (`cloudamqp/lavinmq:2.11.1`).
  AMQP on port 5672, management UI on 15672 (`guest` / `guest`).

## [zulip-notifier/1.0.1] - 2026-11-04

- Zulip `POST /api/v1/messages` is form-urlencoded. A JSON body is not read, so
  `content` is missing (`REQUEST_VARIABLE_MISSING`). HTTP failures include the
  Zulip response body.


## [zulip-notifier/1.0.0] - 2026-11-03

- Zulip notifier (`boomerang-zulip-notifier`). Channel and topic endpoints,
  JSON `POST` to `{site_url}/api/v1/messages`, Basic auth with the bot email
  and API key, and the same external sentinel as email, telegram, and ntfy.


## Repository — 2026-10-10

- Removes the earthquake feed producer and the Compose demo (`make stack-up-demo`).

- **Repository releases stop at 2.1.1. A service tag `name/x.y.z` publishes
the GHCR image and the PyPI package `boomerang-<name>` at that version**
(`subscription/1.0.0`, `alert-engine/1.0.0`, `email-notifier/1.0.0`,
`telegram-notifier/1.0.0`, `ntfy-notifier/1.0.0`).


## [ntfy-notifier/1.0.0] - 2026-10-10

- ntfy notifier (`boomerang-ntfy-notifier`). Topic endpoints, JSON publish
  to `app.ntfy.server_url`, optional bearer token, and the same external
  sentinel as email and telegram.


## [2.1.1] - 2026-10-08

- Sentinel Down and Recovered notifications use the structured alert layout
  (`category` `kontiki.sentinel`, banner **Down** or **Recovered**, attribute
  `watchdog`). Down is critical, Recovered is low.

## [2.1.0] - 2026-10-07

- Notifiers (email, telegram): optional external sentinel (`app.sentinel`).
  `POST /watchdogs/{name}/heartbeat` refreshes a watchdog; a timeout sends
  `DOWN {name}` and a later heartbeat sends `RECOVERED {name}` on a configured
  endpoint, without the bus.
- Service registration reports the `kontiki-boomerang` package version.

## [2.0.0] - 2026-09-29

Breaking runtime upgrade to Kontiki 2. Development status: Beta.

- `boomerang-contracts` 2.0.0: `NotificationRequest` is `channel`,
  `endpoint_key`, and `message`.
- Subscriptions are a map of rule id to `category`, optional `event_type` and `criteria`, and `endpoints`. Matching
  endpoints are deduplicated on `(channel, endpoint_key)`.
- Requires Kontiki `>=2.0.0,<3.0.0` and RabbitMQ `>=4.3` (quorum queues).
  Compose image `rabbitmq:4.3-management`. Before the first start, delete
  existing classic `{service}.{event}.queue` queues: they cannot be redeclared
  as quorum.
- Event handlers reconstruct `NormalizedAlert` and `NotificationRequest` from
  their type hints. `get_recipients_for_alert` still takes the JSON object
  under the RPC keyword `alert`.
- Stack logging uses `logging.directory` and a `RotatingFileHandler` (Kontiki
  file naming `{service_name}-{short_instance_id}.log`). Per-service
  `logging.handlers.file.filename` entries removed.
- Registry stack config: `event_tracker.*` → `activity_tracker.*`.

## [1.0.0] - 2026-09-13

First stable release. YAML targeting and bus contracts
(`NormalizedAlert`, `NotificationRequest`) are unchanged.

- Requires Kontiki `>=1.5.0`.
- `boomerang-contracts` 1.0.0: public surface is catalogues, ingest/delivery
  models, and endpoint field helpers. Drops unused CRUD endpoint request
  models and notification outcome/error types. Both packages: Production/Stable.

## [0.4.0] - 2026-07-24

- Email notifier: structured alerts as multipart plain+HTML (event_type
  subject/banner, humanized attributes, Message when body ≠ title), aligned
  with Telegram. Shared parsing in `notifiers.common.structured_alert`.
- Notifiers (email, telegram): handlers reduced to delivery only; drop
  `alerting.notification.delivered` / `.failed` events (failures surface through
  Kontiki exception / alerting). Docs (features, contracts, READMEs, quickstart)
  aligned; demo overlay ships earthquake subscription (`magnitude >= 2`) to
  Telegram + MailHog email.
- Alert-engine: trust the bus contract (`NormalizedAlert`) and subscription RPC
  recipient rows (no defensive skip of incomplete fields).
- Subscription: area criteria only via `area.<type>` (remove unused `area_type` /
  `area_value` facts); docs aligned.

## [0.3.1] - 2026-07-23

- Telegram structured alerts: banner title prefers humanized `event_type`
  (falls back to last category segment when missing). Category icons stay
  from `app.telegram.category_icons`.

## [0.3.0] - 2026-07-23

- Docs: subscription YAML keys described as **audience** then **rule id**
  (not end-user / not sent to notifiers); examples use `ops` / `quakes`.
- Docs: adds `docs/configuration.md` and `docs/boomerang-config.example.yaml`
  (Boomerang `app.*` reference, Kontiki-style).
- Telegram notifier: generic structured alert rendering — category emojis come
  from optional `app.telegram.category_icons` (YAML); attribute labels are
  auto-humanized; attribute order follows the producer dict. Removes hardcoded
  domain display tables from the formatter.
- Telegram structured alerts: always show the alert **body** as a `Message:` line
  when it adds information beyond the title (including when attributes are
  present). Fixes dropped exception text and similar free-form bodies.

## [0.2.0] - 2026-07-21

- Requires Kontiki `>=1.3.0`. Compose healthchecks use the registry live probe
  `GET /live/{service}` (including bus-only notifiers), instead of process cmdline
  or service-local HTTP docs checks.
- Simplifies the earthquake demo: drops the fake `subscription_area` label;
  alerts use empty `areas`; catalog criterion is magnitude only. README demo
  subscription filters on `magnitude >= 4.5`.
- README: adds Install (`kontiki-boomerang` / `boomerang-contracts`).
- Subscription rules: `criteria` is optional; omit it for attribute catch-all
  (no more `key: "*"` / `value: "*"` no-op). When present, `all_of` must be
  non-empty. Legacy `*/*` criteria still match.

## [0.1.0] - 2026-07-19

Initial public release on PyPI (`kontiki-boomerang`, `boomerang-contracts`).

- YAML-only core: `subscription-service`, `alert-engine-service` (`alert.normalized`,
  `POST /alerts`), email and telegram notifiers (`app.endpoints`).
- Shared contracts package for producers and notifiers.
- Demo producer `earthquake-feed-service` and Compose quickstart (Telegram).
- See `docs/features.md` and `docs/contracts.md`.
