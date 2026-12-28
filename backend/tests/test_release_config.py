import pytest
from pydantic import ValidationError

from app.config import Settings
from app.main import app


def test_production_rejects_missing_or_weak_secret_key():
    with pytest.raises(ValidationError, match="Production requires SECRET_KEY"):
        Settings(app_env="production")

    with pytest.raises(ValidationError, match="Production requires SECRET_KEY"):
        Settings(app_env="production", secret_key="too-short", support_email="support@example.com")


def test_production_accepts_a_long_secret_key():
    settings = Settings(app_env="production", secret_key="a" * 48, support_email="support@example.com")
    assert settings.app_env == "production"


def test_production_requires_a_support_email():
    with pytest.raises(ValidationError, match="Production requires SUPPORT_EMAIL"):
        Settings(app_env="production", secret_key="a" * 48)


def test_public_legal_pages_are_registered():
    paths = {route.path for route in app.routes}
    assert "/privacy" in paths
    assert "/delete-account" in paths
