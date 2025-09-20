import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI", "mysql://root:root@db/portal")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UNIFI_URL = os.getenv("UNIFI_URL", "https://192.168.1.4:8443")
    