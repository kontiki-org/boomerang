from boomerang_contracts.notification.channel_catalog import NotificationChannelCatalog
from boomerang_contracts.notification.message import NotificationRequest
from kontiki.messaging import Messenger, on_event, rpc
from kontiki.registry import degraded_on

from boomerang.core.service_contracts.notifiers.zulip.service import (
    ZULIP_NOTIFIER_SERVICE_NAME,
)
from boomerang.services.notifiers.common.sentinel import SentinelDelegate
from boomerang.services.notifiers.common.service import SentinelHttp
from boomerang.services.notifiers.zulip.config import ZulipNotifierConfig
from boomerang.services.notifiers.zulip.delegate import ZulipNotifierDelegate


class ZulipNotifierService(SentinelHttp):
    name = ZULIP_NOTIFIER_SERVICE_NAME
    config_model = ZulipNotifierConfig
    delegate = ZulipNotifierDelegate()
    sentinel = SentinelDelegate(delegate)
    messenger = Messenger()

    # ------------------------------------------------------------
    # Notification delivery
    # ------------------------------------------------------------

    @rpc
    async def get_notification_channel_catalog(self) -> NotificationChannelCatalog:
        """Return the Zulip channel fields used to configure an endpoint."""
        catalog = await self.delegate.get_notification_channel_catalog()
        return catalog.model_dump(mode="json", exclude_none=True)

    @on_event("zulip.alerting.notification.requested")
    async def on_notification_requested(self, payload: NotificationRequest):
        """Deliver the notification request through Zulip."""
        await self.delegate.send_notification(payload)

    # ------------------------------------------------------------
    # Degraded status
    # ------------------------------------------------------------

    @degraded_on
    def is_degraded(self):
        return self.delegate.is_degraded_due_to_api_failures()
