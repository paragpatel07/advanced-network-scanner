import socket

def check_banner(target, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        sock.connect((target, port))
        sock.send(b"HEAD / HTTP/1.1\r\n\r\n")
        banner = sock.recv(1024)
        sock.close()
        return banner.decode(errors="ignore").strip()
    except:
        return None
