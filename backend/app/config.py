from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    database_url: str = "sqlite:///./haven.db"
    # Kept only as a local-development fallback. Production startup rejects it.
    secret_key: str = "dev-only-change-me-use-a-long-random-string-in-production"
    token_minutes: int = 60 * 24 * 14
    upload_dir: str = "uploads"
    water_rate_per_unit: float = 150.0   # KES per unit (m3)
    large_jump_units: float = 30.0       # readings above this need confirmation
    max_photo_mb: int = 10
    meter_model_dir: str = "models/meter_reader"
    bill_due_days: int = 7               # water bills fall due this many days after the reading
    firebase_credentials_file: str | None = None  # path to a Firebase service-account JSON

    support_email: str = ""  # shown on the privacy and account deletion pages

    @model_validator(mode="after")
    def require_production_secret(self):
        if self.app_env.strip().lower() in {"prod", "production"}:
            key = self.secret_key.strip()
            if len(key) < 32 or key == "dev-only-change-me-use-a-long-random-string-in-production":
                raise ValueError(
                    "Production requires SECRET_KEY to be set to a random value of at least 32 characters."
                )
            if not self.support_email.strip():
                raise ValueError("Production requires SUPPORT_EMAIL for privacy and account-deletion requests.")
        return self


settings = Settings()
