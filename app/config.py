import os
from dotenv import load_dotenv
from functools import lru_cache

load_dotenv()

class Settings:
    APP_NAME: str = "Vibecoding Backend"
    YANDEX_GEOCODER_API_KEY: str | None = os.getenv("YANDEX_GEOCODER_API_KEY")
    YANDEX_GEOCODER_URL: str = "https://geocode-maps.yandex.ru/1.x/"
    OSRM_BASE_URL: str = "https://router.project-osrm.org"

@lru_cache
def get_settings() -> Settings:
    return Settings()
