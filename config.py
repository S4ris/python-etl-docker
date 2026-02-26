import os
from dotenv import load_dotenv

load_dotenv()

REQUIRED_ENV_VARS = [
	"DB_HOST",
	"DB_NAME",
	"DB_USER",
	"DB_PASS"
]

missing = [ var for var in REQUIRED_ENV_VARS if not os.getenv(var)]

if missing:
	raise EnvironmentError(
		f"Missing required environment variables: {', '.join(missing)}"
	)

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
