from dotenv import load_dotenv
import requests
import os
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

load_dotenv()
UNIFI_URL = os.getenv("UNIFI_URL", "https://192.168.1.4:8443")
UNIFI_USER = os.getenv("UNIFI_USER", "admin")
UNIFI_PASS = os.getenv("UNIFI_PASS", "password")
SITE_ID = os.getenv("UNIFI_SITE", "default")

def authorize_guest(mac):
    try:
        session = requests.Session()
        
        # login
        print(f"Logging in with username: {UNIFI_USER} and password: {UNIFI_PASS}")
        login_resp = session.post(
            f"{UNIFI_URL}/api/login",
            json={"username": UNIFI_USER, "password": UNIFI_PASS},
            verify=False
        )

        # Check if login was successful
        if login_resp.status_code != 200:
            print(f"Login failed: {login_resp.status_code} - {login_resp.text}")
            return False

        # authorize guest (24h = 1440 minutes)
        print(f"Authorizing guest with MAC address: {mac}")
        auth_resp = session.post(
            f"{UNIFI_URL}/api/s/{SITE_ID}/cmd/stamgr",
            json={"cmd": "authorize-guest", "mac": mac, "minutes": 1440},
            verify=False
        )

        if auth_resp.status_code != 200:
            print(f"Authorization failed: {auth_resp.status_code} - {auth_resp.text}")
            return False

        print(f"Authorization successful for MAC: {mac}")
        return True
    except Exception as e:
        print(f"UniFi API error: {e}")
        return False
