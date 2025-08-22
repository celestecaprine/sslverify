#!/usr/bin/env python3
from prometheus_client import start_http_server, Summary, Gauge
from datetime import datetime, timedelta
from src import ssl_check
import time
import os

if __name__ == "__main__":
    if "SSLVERIFY_DOMAINS" in os.environ:
        if "SSLVERIFY_PORT" not in os.environ:
            port = 8000
        else:
            port = os.environ["SSLVERIFY_PORT"]
        domains = os.environ["SSLVERIFY_DOMAINS"].split(",")
        validdict = {}
        expiredict = {}
        for i in domains:
            key = i
            value = Gauge(f"{i.replace(".", "_dot_")}_valid", f"Gauge for if {i}'s SSL certificate is valid")
            validdict[key] = value
            value = Gauge(f"{i.replace(".", "_dot_")}_expiry_in_days", f"Gauge for days until {i}'s SSL certificate expires")
            expiredict[key] = value
        print("Starting Web Server at 8000...")
        start_http_server(8000)
        while True:
            for i in domains:
                try:
                    validdict[i].set(1)
                    expiredict[i].set((ssl_check.check_domain(i) - datetime.now()).days)
                except Exception as e:
                    validdict[i].set(0)
                    expiredict[i].set(0)
                    print(f"Failed to retrieve SSL certificate for {i}: {e}")
            time.sleep(1)
        
    else:
        print("No domains specified, please use the 'SSLVERIFY_DOMAINS' environment variable.")
        exit(1)