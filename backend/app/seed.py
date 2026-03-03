from datetime import datetime, timedelta
import random
from sqlalchemy.orm import Session

from . import models, schemas, crud


# Seed data configuration
WORKERS = [
    {"worker_id": "W1", "name": "John Smith"},
    {"worker_id": "W2", "name": "Jane Doe"},
    {"worker_id": "W3", "name": "Mike Johnson"},
    {"worker_id": "W4", "name": "Sarah Williams"},
    {"worker_id": "W5", "name": "David Brown"},
    {"worker_id": "W6", "name": "Emily Davis"},
]

WORKSTATIONS = [
    {"station_id": "S1", "name": "Assembly Line 1", "station_type": "assembly"},
    {"station_id": "S2", "name": "Assembly Line 2", "station_type": "assembly"},
    {"station_id": "S3", "name": "Quality Check 1", "station_type": "quality"},
    {"station_id": "S4", "name": "Packaging Station 1", "station_type": "packaging"},
    {"station_id": "S5",