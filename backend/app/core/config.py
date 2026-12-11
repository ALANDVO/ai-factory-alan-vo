"""Application configuration using pydantic-settings."""
from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os


def get_version() -> str:
    """Read version from VERSION file."""
    version_file = "/var/lib/alan-portfolio/workspaces/alan/ai-factory-alan-vo/VERSION"
    try:
        with open(version_file, "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return "unknown"


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # App metadata
    app_name: str = "ai-factory"
    app_version: str = get_version()
    debug: bool = False

    # Database
    database_url: str = "sqlite+aiosqlite:///./ai_factory.db"

    # GitHub
    github_token: Optional[str] = None
    github_user: str = "ALANDVO"
    github_email: str = "alanvo@gmail.com"

    # Local paths
    base_dir: str = "~/ai-factory/repos"
    log_file: str = "~/ai-factory/pushed.log"
    state_file: str = "~/ai-factory/state.json"

    # Keycloak / OIDC
    keycloak_url: Optional[str] = None
    keycloak_realm: Optional[str] = None
    keycloak_client_id: Optional[str] = None
    keycloak_client_secret: Optional[str] = None
    oidc_issuer_url: Optional[str] = None

    # LLM providers
    llm_provider: Optional[str] = None
    llm_model: Optional[str] = None
    llm_base_url: Optional[str] = None
    llm_api_key: Optional[str] = None

    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    @property
    def base_path(self) -> Path:
        return Path(self.base_dir).expanduser()

    @property
    def log_path(self) -> Path:
        return Path(self.log_file).expanduser()

    @property
    def state_path(self) -> Path:
        return Path(self.state_file).expanduser()


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


def validate_docker_compose_config() -> tuple[bool, str]:
    """Validate that docker-compose config has required services.

    Returns:
        tuple of (valid: bool, message: str)
    """
    import yaml
    from pathlib import Path

    compose_file = Path("/var/lib/alan-portfolio/workspaces/alan/ai-factory-alan-vo/compose.yaml")

    if not compose_file.exists():
        return False, f'Docker compose file not found: {compose_file}'

    with open(compose_file) as f:
        config = yaml.safe_load(f)

    services = config.get('services', {})
    required = ['backend', 'frontend', 'db']

    missing = [s for s in required if s not in services]
    if missing:
        return False, f'Missing required services: {missing}'

    # Check each required service has a healthcheck
    for svc_name in required:
        svc = services.get(svc_name, {})
        if 'healthcheck' not in svc:
            return False, f'Service {svc_name} missing healthcheck'

    # Check backend service has DATABASE_URL set
    backend_svc = services.get('backend', {})
    backend_env = backend_svc.get('environment', [])
    db_url_found = any(env_var.startswith('DATABASE_URL=') or env_var.startswith('DATABASE_URL ') for env_var in backend_env)
    if not db_url_found:
        return False, 'Backend service missing DATABASE_URL environment variable'

    return True, 'Docker compose configuration is valid'
"""Application configuration using pydantic-settings."""
from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os


def get_version() -> str:
    """Read version from VERSION file."""
    version_file = "/var/lib/alan-portfolio/workspaces/alan/ai-factory-alan-vo/VERSION"
    try:
        with open(version_file, "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return "unknown"


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # App metadata
    app_name: str = "ai-factory"
    app_version: str = get_version()
    debug: bool = False

    # Database
    database_url: str = "sqlite+aiosqlite:///./ai_factory.db"

    # GitHub
    github_token: Optional[str] = None
    github_user: str = "ALANDVO"
    github_email: str = "alanvo@gmail.com"

    # Local paths
    base_dir: str = "~/ai-factory/repos"
    log_file: str = "~/ai-factory/pushed.log"
    state_file: str = "~/ai-factory/state.json"

    # Keycloak / OIDC
    keycloak_url: Optional[str] = None
    keycloak_realm: Optional[str] = None
    keycloak_client_id: Optional[str] = None
    keycloak_client_secret: Optional[str] = None
    oidc_issuer_url: Optional[str] = None

    # LLM providers
    llm_provider: Optional[str] = None
    llm_model: Optional[str] = None
    llm_base_url: Optional[str] = None
    llm_api_key: Optional[str] = None

    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    @property
    def base_path(self) -> Path:
        return Path(self.base_dir).expanduser()

    @property
    def log_path(self) -> Path:
        return Path(self.log_file).expanduser()

    @property
    def state_path(self) -> Path:
        return Path(self.state_file).expanduser()


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
def validate_docker_compose_config() -> tuple[bool, str]:
    """Validate that docker-compose config has required services.

    Returns:
        tuple of (valid: bool, message: str)
    """
    import yaml
    from pathlib import Path

    compose_file = Path('/var/lib/alan-portfolio/workspaces/alan/ai-factory-alan-vo/compose.yaml')

    if not compose_file.exists():
        return False, f'Docker compose file not found: {compose_file}'

    with open(compose_file) as f:
        config = yaml.safe_load(f)

    services = config.get('services', {})
    required = ['backend', 'frontend', 'db']

    missing = [s for s in required if s not in services]
    if missing:
        return False, f'Missing required services: {missing}'

    # Check each required service has a healthcheck
    for svc_name in required:
        svc = services.get(svc_name, {})
        if 'healthcheck' not in svc:
            return False, f'Service {svc_name} missing healthcheck'

    return True, 'Docker compose configuration is valid'
