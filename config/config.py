from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_USER:str
    DB_PASSWORD:str
    DB_PORT:int
    DB_HOST:str
    DB_DIALECT:str
    DB_NAME:str
    JWT_SECRET_KEY:str
    JWT_ALGORITHM:str
    ACCESS_TOKEN_EXPIRE_MINUTES:int
    REFRESH_TOKEN_EXPIRE_DAYS:int

    class Config:
        env_file = ".env"

    
    def get_db_url(self):
        return f"{self.DB_DIALECT}://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
    def get_jwt_creds(self):
        return self.JWT_SECRET_KEY,self.JWT_ALGORITHM,self.ACCESS_TOKEN_EXPIRE_MINUTES,self.REFRESH_TOKEN_EXPIRE_DAYS

settings=Settings()