import socket
import subprocess
import urllib.request


def network_info():
    print("\n--- NETWORK INFORMATION ---\n")

    try:
        result = subprocess.run(
            ["ip", "addr"],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Unable to retrieve network information.")

    except FileNotFoundError:
        print("'ip' command is not available.")

    except subprocess.TimeoutExpired:
        print("Network command timed out.")

    except Exception as error:
        print(f"Error: {error}")


def internet_test():
    print("\n--- INTERNET CONNECTIVITY TEST ---")

    try:
        request = urllib.request.Request(
            "https://www.google.com",
            method="HEAD",
            headers={"User-Agent": "X7SHAFIN-Toolkit/2.0"}
        )

        with urllib.request.urlopen(
            request,
            timeout=8
        ) as response:
            print("Internet Status: Connected")
            print(f"HTTP Status: {response.status}")

    except Exception:
        print("Internet Status: Not available or connection failed.")


def dns_lookup(hostname):
    print("\n--- DNS LOOKUP ---")

    if not hostname:
        print("Please enter a valid domain name.")
        return

    try:
        results = socket.getaddrinfo(hostname, None)

        addresses = sorted({
            result[4][0]
            for result in results
        })

        print(f"\nDomain: {hostname}")

        for address in addresses:
            print(f"IP Address: {address}")

    except socket.gaierror:
        print("DNS lookup failed.")

    except Exception as error:
        print(f"Error: {error}")kooks
