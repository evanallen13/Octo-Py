import hashlib
import hmac

import pytest

from octopy import parse_event, verify_signature

SECRET = "It's a Secret to Everybody"
PAYLOAD = b"Hello, World!"
# Example from GitHub's "Validating webhook deliveries" docs
SIGNATURE = "sha256=757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"


def test_github_docs_example_signature():
    assert verify_signature(SECRET, PAYLOAD, SIGNATURE)
    assert not verify_signature(SECRET, PAYLOAD + b"!", SIGNATURE)
    assert not verify_signature(SECRET, PAYLOAD, "")


def test_parse_event():
    body = b'{"action": "opened", "number": 1}'
    sig = "sha256=" + hmac.new(b"s3", body, hashlib.sha256).hexdigest()
    event = parse_event({"X-GitHub-Event": "pull_request", "X-GitHub-Delivery": "d1",
                         "X-Hub-Signature-256": sig}, body, secret="s3")
    assert event["event"] == "pull_request" and event["action"] == "opened"
    with pytest.raises(ValueError):
        parse_event({"X-Hub-Signature-256": sig}, body, secret="wrong")
