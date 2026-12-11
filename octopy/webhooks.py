"""Helpers for receiving GitHub webhooks."""
from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any, Mapping, Union


def verify_signature(secret: Union[str, bytes], payload: bytes, signature_header: str) -> bool:
    """Check a webhook's ``X-Hub-Signature-256`` header.

    Args:
        secret: The webhook secret configured on GitHub.
        payload: The raw request body, exactly as received (bytes).
        signature_header: The ``X-Hub-Signature-256`` header value (``sha256=...``).

    Returns:
        ``True`` if the signature is valid. Uses a constant-time comparison.
    """
    if not signature_header or not signature_header.startswith("sha256="):
        return False
    key = secret.encode("utf-8") if isinstance(secret, str) else secret
    expected = "sha256=" + hmac.new(key, payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature_header)


def parse_event(headers: Mapping[str, str], payload: bytes,
                secret: Union[str, bytes, None] = None) -> dict:
    """Verify (optionally) and decode a webhook delivery.

    Returns:
        ``{"event": ..., "action": ..., "delivery": ..., "payload": {...}}``

    Raises:
        ValueError: if ``secret`` is given and the signature doesn't match.
    """
    lowered = {k.lower(): v for k, v in headers.items()}
    if secret is not None and not verify_signature(
            secret, payload, lowered.get("x-hub-signature-256", "")):
        raise ValueError("Webhook signature verification failed")
    body: Any = json.loads(payload.decode("utf-8")) if payload else {}
    return {
        "event": lowered.get("x-github-event"),
        "action": body.get("action") if isinstance(body, dict) else None,
        "delivery": lowered.get("x-github-delivery"),
        "payload": body,
    }
