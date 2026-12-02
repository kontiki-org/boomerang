from boomerang_contracts.alert.catalog import AlertSubscriptionCatalog
from boomerang_contracts.alert.normalized import NormalizedAlert
from boomerang_contracts.notification.channel_catalog import NotificationChannelsCatalog
from kontiki.messaging import Messenger, rpc
from kontiki.web import http

from boomerang.core.service_contracts.subscription.service import (
    SUBSCRIPTION_SERVICE_NAME,
)
from boomerang.services.subscription.config import SubscriptionConfig
from boomerang.services.subscription.delegates.catalog import (
    CatalogDelegate,
    CatalogNotConfigured,
)
from boomerang.services.subscription.delegates.subscription import SubscriptionDelegate

# -------------------------------------------------------------------------
# Subscription service
# -------------------------------------------------------------------------


class SubscriptionService:
    name = SUBSCRIPTION_SERVICE_NAME
    config_model = SubscriptionConfig
    subscriptions = SubscriptionDelegate()
    catalogs = CatalogDelegate()
    messenger = Messenger()
    http_error_handlers = {
        CatalogNotConfigured: (409, None),
    }

    # -------------------------------------------------------------------------
    # Subscriptions management
    # -------------------------------------------------------------------------

    @rpc
    async def get_recipients_for_alert(
        self, alert: NormalizedAlert
    ) -> list[dict[str, str]]:
        """Return the endpoints that should receive this alert."""
        return self.subscriptions.get_recipients_for_alert(alert.model_dump())

    # -------------------------------------------------------------------------
    # Catalog management
    # -------------------------------------------------------------------------

    @rpc(errors=[CatalogNotConfigured])
    async def get_alert_subscription_catalog(self) -> AlertSubscriptionCatalog:
        """Return the alert categories available for subscription."""
        catalog = await self.catalogs.get_alert_subscription_catalog(self.messenger)
        return catalog.model_dump(mode="json")

    @rpc(errors=[CatalogNotConfigured])
    async def get_notification_channels_catalog(self) -> NotificationChannelsCatalog:
        """Return the notification channels and their endpoint fields."""
        catalog = await self.catalogs.get_notification_channels_catalog(self.messenger)
        return catalog.model_dump(mode="json", exclude_none=True)

    @http("/alert-catalog", "GET", version="v1", errors=[CatalogNotConfigured])
    async def get_alert_subscription_catalog_http(self, request):
        _ = request
        catalog = await self.catalogs.get_alert_subscription_catalog(self.messenger)
        return catalog.model_dump(mode="json")

    @http(
        "/notification-channels/catalog",
        "GET",
        version="v1",
        errors=[CatalogNotConfigured],
    )
    async def get_notification_channels_catalog_http(self, request):
        _ = request
        catalog = await self.catalogs.get_notification_channels_catalog(self.messenger)
        return catalog.model_dump(mode="json", exclude_none=True)
