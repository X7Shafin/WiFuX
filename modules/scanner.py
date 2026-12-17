import socket


COMMON_PORTS = {
    22: "SSH",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    8080: "HTTP-ALT",
    8443: "HTTPS-ALT"
}


def localhost_scan():
    print("\n--- LOCALHOST PORT CHECK ---")
    print("Target: 127.0.0.1")
    print("Checking selected local TCP ports...\n")

    found = []

    for port, service in COMMON_PORTS.items():
        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(0.5)

        try:
            result = sock.connect_ex(("127.0.0.1", port))

            if result == 0:
                status = "OPEN"
                found.append((port, service))

            else:
                status = "CLOSED"

            print(
                f"Port {port:<5} | "
                f"{service:<10} | {status}"
            )

        except OSError as error:
            print(f"Port {port}: Error - {error}")

        finally:
            sock.close()

    print("\n--- SCAN SUMMARY ---")

    if found:
        print("Open localhost ports:")

        for port, service in found:
            print(f"{port} - {service}")

    else:
        print("No selected open ports found.")
