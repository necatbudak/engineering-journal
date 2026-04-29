"""Probe a short list of TCP ports with a bounded timeout."""
import socket


def open_ports(host, ports, timeout=0.5):
    found = []
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            if sock.connect_ex((host, port)) == 0:
                found.append(port)
    return found


if __name__ == "__main__":
    print(open_ports("127.0.0.1", [8080, 80, 443]))
# Reviewed 2026-04-29
