import jwt
from datetime import datetime,timedelta,timezone
from jwt import ExpiredSignatureError,InvalidTokenError
from config.config import settings
from fastapi import HTTPException

(
    JWT_SECRET_KEY,
    JWT_ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    REFRESH_TOKEN_EXPIRE_DAYS
)=settings.get_jwt_creds()

def create_access_token(data:dict):
    to_encode=data.copy()
    expiry=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({
        "exp":expiry
    })
    return jwt.encode(
        to_encode,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

def create_refresh_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({
        "exp":expire,
        "type":"refresh"
    })
    return jwt.encode(
        to_encode,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )
def decode_access_token(token:str):
    try:
        payload=jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )
        return payload
    except ExpiredSignatureError as e:
        raise HTTPException(401,f"Token is Expired {str(e)}")
    except InvalidTokenError as e:
        raise HTTPException(401,f"Invalid Token {str(e)}")

