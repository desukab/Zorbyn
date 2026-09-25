from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    environment: str = "development"
    database_url: str = "postgresql+psycopg://zorbyn:zorbyn@localhost:5432/zorbyn"
    copernicus_stac_url: str = "https://stac.dataspace.copernicus.eu/v1/"
    hyderabad_min_lon: float = 78.20
    hyderabad_max_lon: float = 78.65
    hyderabad_min_lat: float = 17.20
    hyderabad_max_lat: float = 17.60

settings = Settings()
