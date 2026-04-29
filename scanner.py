import argparse
from concurrent.futures import ThreadPoolExecutor
from utils import scan_port, get_service_name, get_vulnerability_hint
from banner import check_banner
import json

def scan_single(target, port):
    if scan_port(target, port):
        service = get_service_name(port)
        banner = check_banner(target, port)
        vuln = get_vulnerability_hint(port)

        return {
            "port": port,
            "service": service,
            "banner": banner,
            "vulnerability": vuln
        }
    return None


def main():
    parser = argparse.ArgumentParser(description="Advanced Network Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP or domain")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range")

    args = parser.parse_args()

    start_port, end_port = map(int, args.ports.split("-"))
    ports = range(start_port, end_port + 1)

    print(f"\n[+] Scanning {args.target}...\n")

    results = []

    with ThreadPoolExecutor(max_workers=100) as executor:
        futures = [executor.submit(scan_single, args.target, port) for port in ports]

        for future in futures:
            result = future.result()
            if result:
                print(f"[OPEN] {result['port']} | {result['service']}")
                if result['banner']:
                    print(f"       Banner: {result['banner']}")
                if result['vulnerability']:
                    print(f"       ⚠️ {result['vulnerability']}")

                results.append(result)

    with open("results.json", "w") as f:
        json.dump(results, f, indent=4)

    print(f"\n[+] Scan Complete. Open Ports: {len(results)}")
    print("[+] Results saved to results.json")


if __name__ == "__main__":
    main()
