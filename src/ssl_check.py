import ssl
import socket
from datetime import datetime, timedelta

def check_domain(url: str):
    context = ssl.create_default_context()
    conn = context.wrap_socket(socket.socket(socket.AF_INET),
                           server_hostname=url)
    conn.connect((url, 443))
    expiry = conn.getpeercert().get("notAfter")
    #print(datetime.strptime(expiry, "%b %d %H:%M:%S %Y %Z") - datetime.now())
    return datetime.strptime(expiry, "%b %d %H:%M:%S %Y %Z")