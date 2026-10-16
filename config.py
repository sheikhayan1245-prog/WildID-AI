from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATABASE_DIR = BASE_DIR / "database"
LOGS_DIR = BASE_DIR / "logs"

# SQLite database
DATABASE_PATH = DATABASE_DIR / "wildid.db"

# Alert thresholds in kilometers (prototype/demo values only)
RED_ALERT_DISTANCE_KM = 2.0
YELLOW_ALERT_DISTANCE_KM = 5.0

# Pipeline settings
VIDEO_PATH = DATA_DIR / "videos" / "Waghdoh  video.mp4"
FRAME_SKIP = 10

# Prototype settings
DEMO_MODE = True
# Village coordinates near Tadoba
# Reference points for hackathon demonstration; not surveyed boundaries.
# Coordinates should be verified against the official source before deployment.
VILLAGES = {
    "Moharli": {
        "latitude": 20.177787,
        "longitude": 79.338898,
    },
    "Dewada": {
        "latitude": 20.134964,
        "longitude": 79.372084,
    },
    "Adegaon": {
        "latitude": 20.111250,
        "longitude": 79.352244,
    },
    "Zari": {
        "latitude": 20.099519,
        "longitude": 79.513446,
    },
    "Mamla": {
        "latitude": 20.039313,
        "longitude": 79.386389,
    },
}
# Simulated camera locations for hackathon testing.
# These are DEMO DATA, not actual installed camera locations.
DEMO_CAMERAS = {
    "DEMO-CAM-01": {
        "name": "Moharli Demo Camera",
        "latitude": 20.180000,
        "longitude": 79.342000,
    },
    "DEMO-CAM-02": {
        "name": "Dewada Demo Camera",
        "latitude": 20.138000,
        "longitude": 79.376000,
    },
    "DEMO-CAM-03": {
        "name": "Adegaon Demo Camera",
        "latitude": 20.114000,
        "longitude": 79.356000,
    },
    "DEMO-CAM-04": {
        "name": "Zari Demo Camera",
        "latitude": 20.103000,
        "longitude": 79.509000,
    },
    "DEMO-CAM-05": {
        "name": "Mamla Demo Camera",
        "latitude": 20.043000,
        "longitude": 79.390000,
    },
}