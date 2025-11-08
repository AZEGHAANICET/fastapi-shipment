from pydantic_settings import BaseSettings



class DatabaseSettings(BaseSettings):
    POSTGRES_SERVER:str
    POSTGRES_USER:str
    POSTGRES_PASSWORD:str
    POSTGRES_DB:str
    POSTGRES_PORT:int

    class Config:
        env_file = ".env"
        env_ignore_empty=True
        extra="ignore"
    def POSTGRES_URL(self):
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

settings = DatabaseSettings()
