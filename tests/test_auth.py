"""GitHub App authentication: JWTs, installation lookup and token refresh."""
import json
import time

import jwt
import pytest
import responses
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from octopy import AppInstallationAuth, ConfigurationError, OctoPy, TokenAuth

API = "https://api.github.com"


@pytest.fixture(scope="module")
def keypair():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                            serialization.NoEncryption()).decode()
    return pem, key.public_key()


def _iso(seconds_from_now: float) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + seconds_from_now))


def test_token_auth_never_prints_the_token():
    assert "secret" not in repr(TokenAuth("secret"))
    assert "secret" not in repr(OctoPy(token="secret"))


@responses.activate
def test_app_installation_on_org_is_looked_up_and_token_cached(keypair):
    pem, public = keypair
    responses.get(f"{API}/orgs/acme/installation", json={"id": 42})
    responses.post(f"{API}/app/installations/42/access_tokens", status=201,
                   json={"token": "ghs_one", "expires_at": _iso(3600)})
    responses.get(f"{API}/orgs/acme/repos", json=[])

    gh = OctoPy(app_id=123, org="acme", private_key=pem)
    gh.repos.list_for_org("acme")
    gh.repos.list_for_org("acme")

    lookup, mint, call1, call2 = responses.calls
    app_jwt = lookup.request.headers["Authorization"].split()[1]
    claims = jwt.decode(app_jwt, public, algorithms=["RS256"])
    assert claims["iss"] == "123" and claims["exp"] - claims["iat"] <= 600
    assert mint.request.headers["Authorization"] == f"Bearer {app_jwt}"
    assert call1.request.headers["Authorization"] == "Bearer ghs_one"
    assert call2.request.headers["Authorization"] == "Bearer ghs_one"  # cached, not re-minted
    assert gh.create_token() == "ghs_one"


@responses.activate
def test_installation_token_refreshes_before_expiry(keypair):
    pem, _ = keypair
    responses.post(f"{API}/app/installations/7/access_tokens", status=201,
                   json={"token": "ghs_old", "expires_at": _iso(60)})  # inside refresh margin
    responses.post(f"{API}/app/installations/7/access_tokens", status=201,
                   json={"token": "ghs_new", "expires_at": _iso(3600)})
    responses.get(f"{API}/installation/repositories", json={"repositories": []})
    gh = OctoPy(app_id=1, installation_id=7, private_key=pem)
    gh.apps.list_repos_accessible_to_installation()
    gh.apps.list_repos_accessible_to_installation()
    tokens = [c.request.headers["Authorization"] for c in responses.calls
              if "installation/repositories" in c.request.url]
    assert tokens == ["Bearer ghs_old", "Bearer ghs_new"]


@responses.activate
def test_scoped_installation_tokens(keypair):
    pem, _ = keypair
    responses.post(f"{API}/app/installations/7/access_tokens", status=201,
                   json={"token": "ghs_x", "expires_at": _iso(3600)})
    auth = AppInstallationAuth(1, private_key=pem, installation_id=7, repositories=["api"],
                               permissions={"contents": "read"})
    OctoPy(auth=auth).token
    assert json.loads(responses.calls[0].request.body) == {
        "repositories": ["api"], "permissions": {"contents": "read"}}


@responses.activate
def test_ambiguous_installation_is_an_error(keypair):
    pem, _ = keypair
    responses.get(f"{API}/app/installations", json=[
        {"id": 1, "account": {"login": "one"}}, {"id": 2, "account": {"login": "two"}}])
    gh = OctoPy(app_id=1, private_key=pem)
    with pytest.raises(ConfigurationError, match="one, two"):
        gh.token


@responses.activate
def test_as_app_uses_jwt(keypair):
    pem, _ = keypair
    responses.get(f"{API}/app/installations", json=[])
    gh = OctoPy(app_id=1, org="acme", private_key=pem)
    gh.as_app().apps.list_installations()
    assert responses.calls[0].request.headers["Authorization"].count(".") == 2  # a JWT


def test_missing_key_file_is_a_clear_error(tmp_path):
    with pytest.raises(ConfigurationError, match="private key not found"):
        OctoPy(app_id=1, key_path=str(tmp_path / "nope.pem"))


def test_from_env(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", "envtok")
    monkeypatch.setenv("GITHUB_ORG", "acme")
    monkeypatch.setenv("GITHUB_API_URL", "https://ghes.example.com/api/v3")
    gh = OctoPy.from_env()
    assert gh.token == "envtok" and gh.org == "acme"
    assert gh.base_url == "https://ghes.example.com/api/v3"
    assert gh.api_version == "2022-11-28"
