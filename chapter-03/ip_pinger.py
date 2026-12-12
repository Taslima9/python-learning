import os 
import ipaddress

with open("ip.txt", "r") as file:
    with open("ping_results.txt", "w") as results:
        for line in file:
            ip = line.strip()
            if not ip:
                continue

            try:
                ipaddress.IPv4Address(ip)
            except ValueError:
                continue

            response = os.system(f"ping -c 1 -W 2 {ip} > /dev/null 2>&1")

            if response == 0:
                result = f"{ip} -> Online"
            else:
                result = f"{ip} -> No response"

            print(result)
            results.write(result + "\n")