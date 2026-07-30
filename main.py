import sys
import os
from pathlib import Path

# Automatically add the project root directory to Python module search path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.logging import setup_logging
from app.database.mongodb import connect_to_mongo, close_mongo_connection
from app.middleware.cors import setup_cors
from app.middleware.logging_middleware import RequestLoggingMiddleware
from app.exceptions.handlers import register_exception_handlers
from app.api.router import api_router