import os
from urllib.parse import urlparse


def get_env_str(key: str) -> str:
    """Get valid string from env"""

    value = os.getenv(key, '').strip()
    if not value:
        raise EnvironmentError(f'{key} is not set in .env')
    return value


def get_env_int(key: str) -> int:
    """Get valid integer from env"""

    value = os.getenv(key, '').strip()
    if not value:
        raise EnvironmentError(f'{key} is not set in .env')
    if not value.isdigit():
        raise EnvironmentError(f'{key} must be a valid integer, got: \'{value}\'')
    return int(value)


def get_env_url(key: str) -> str:
    """Get valid url from env"""

    value = os.getenv(key, '').strip()
    if not value:
        raise EnvironmentError(f'{key} is not set in .env')
    parsed = urlparse(value)
    if parsed.scheme not in ('http', 'https') or not parsed.netloc:
        raise EnvironmentError(f'{key} must be a valid http/https URL, got: \'{value}\'')
    return value.rstrip('/')
