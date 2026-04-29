import socket

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except:
        return False


def get_service_name(port):
    services = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        80: "HTTP",
        443: "HTTPS",
        3389: "RDP"
    }
    return services.get(port, "Unknown")


def get_vulnerability_hint(port):
    hints = {
        21: "FTP may allow anonymous login",
        23: "Telnet is insecure (no encryption)",
        80: "HTTP is not secure, consider HTTPS",
        3389: "RDP exposed can be brute-forced"
    }
    return hints.get(port, None)
