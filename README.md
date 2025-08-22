# sslverify - daemon for verifying SSL certificates and submitting metrics to Prometheus

Configuration of sslverify is done with two environment variables:

- SSLVERIFY_DOMAINS - A comma-separated list of domains (ex. google.com,apple.com,amazon.com)
- SSLVERIFY_PORT - The port sslverify runs on
