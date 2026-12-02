# -----
# Configured notification endpoints shared by the channel notifiers.
# -----

from boomerang_contracts.exceptions import ValidationError
from boomerang_contracts.notification.validation import validate_endpoint_fields


class ConfiguredEndpointStore:
    def __init__(self, endpoints):
        self._endpoints = endpoints

    def __len__(self):
        return len(self._endpoints)

    def get(self, endpoint_id):
        key = (endpoint_id or "").strip()
        if not key:
            return None
        return self._endpoints.get(key)


def load_configured_endpoints(raw, catalog, check=None):
    endpoints = {}
    for endpoint_id, fields in raw.items():
        key = endpoint_id.strip()
        if not key:
            raise RuntimeError(
                "Invalid app.endpoints configuration: empty endpoint_id."
            )
        try:
            normalized = validate_endpoint_fields(catalog, fields)
        except ValidationError as exc:
            raise RuntimeError(
                f"Invalid app.endpoints configuration for endpoint {key!r}."
            ) from exc
        if check is not None:
            check(key, normalized)
        endpoints[key] = normalized
    return ConfiguredEndpointStore(endpoints)
