# config.py

from urllib.parse import quote_plus

DB_USER = "root"
DB_PASS = quote_plus("kundu@1997")
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "osh"

DATABASE_URL = (
    f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

JWT_SECRET_KEY = "oshea-super-secret-jwt-key"
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

FRONTEND_URL = "http://localhost:3000"
