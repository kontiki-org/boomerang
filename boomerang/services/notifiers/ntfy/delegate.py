import asyncio
import json
import re
import urllib.error
import urllib.request

from boomerang_contracts.notification.message import NotificationRequest
from kontiki.delegate import ServiceDelegate

from boomerang.core.exceptions import ValidationError
from boomerang.services.notifiers.common.endpoints import load_configured_endpoints
from boomerang.services.notifiers.ntfy.channel_catalog import (
    ntfy_notification_channel_catalog,
)
from boomerang.services.notifiers.ntfy.message_formatter import (
    format_ntfy_notification,
    normalize_category_icons,
)

_TOPIC_RE = re.compile(r"[-_A-Za-z0-9]{1,64}")


class NtfyNotifierDelegate(ServiceDelegate):
    async def setup(self):
        def _check_topic(key, fields):
            topic = fields.get("topic", "")
            if not _TOPIC_RE.fullmatch(topic):
                raise RuntimeError(
                    f"Invalid app.endpoints configuration for endpoint {key!r}:"
                    " invalid topic."
                )

        app = self.container.settings.app
        ntfy = app.ntfy
        self._channel_catalog = ntfy_notification_channel_catalog()
        self.channel_id = self._channel_catalog.channel_id
        self.configured_endpoints = load_configured_endpoints(
            app.endpoints,
            self._channel_catalog,
            _check_topic,
        )
        self._token = ntfy.token
        self._server_url = ntfy.server_url
        self._degraded_after_failures = ntfy.degraded_after_failures
        self._category_icons = normalize_category_icons(ntfy.category_icons)
        self._consecutive_api_failures = 0

    async def get_notification_channel_catalog(self):
        return self._channel_catalog

    async def send_notification(self, request: NotificationRequest):
        topic = self._resolve_topic(request)
        payload = format_ntfy_notification(
            request.message,
            category_icons=self._category_icons,
        )

        try:
            await asyncio.to_thread(
                self._send_via_ntfy,
                topic=topic,
                payload=payload,
            )
        except Exception:
            self._consecutive_api_failures += 1
            raise
        self._consecutive_api_failures = 0

    def is_degraded_due_to_api_failures(self):
        threshold = max(1, self._degraded_after_failures)
        return self._consecutive_api_failures >= threshold

    def _resolve_topic(self, request):
        endpoint_key = (request.endpoint_key or "").strip()
        if not endpoint_key:
            raise ValidationError()

        configured = self.configured_endpoints.get(endpoint_key)
        if configured is None:
            raise ValidationError()

        topic = (configured.get("topic") or "").strip()
        if not topic:
            raise ValidationError()
        return topic

    def _send_via_ntfy(self, *, topic, payload):
        body = {"topic": topic, **payload}
        data = json.dumps(body).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        token = (self._token or "").strip()
        if token:
            headers["Authorization"] = f"Bearer {token}"
        request = urllib.request.Request(
            url=f"{self._server_url.rstrip('/')}/",
            method="POST",
            data=data,
            headers=headers,
        )
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                response.read()
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"ntfy api error: {exc.code}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"ntfy api unreachable: {exc.reason}") from exc
