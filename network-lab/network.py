import subprocess
import json


def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )

        return result.stdout

    except subprocess.CalledProcessError as error:
        print(f"Command failed: {error}")
        return None


def get_interfaces():

    output = run_command([
        "ip", "-j", "-details", "link", "show"
    ])

    if not output:
        return []

    interfaces = json.loads(output)

    with open("data/interfaces.json","w") as file:
        json.dump(interfaces,file,indent=4)

    return interfaces


def get_ip_addresses():

    output = run_command([
        "ip", "-j", "addr", "show"
    ])

    if not output:
        return []

    ip_address = json.loads(output)

    with open("data/ip_address.json","w") as file:
        json.dump(ip_address,file,indent=4)

    return ip_address


def get_routes():

    output = run_command([
        "ip", "-j", "route", "show"
    ])

    if not output:
        return []

    routes = json.loads(output)

    with open("data/routes.json","w") as file:
        json.dump(routes,file,indent=4)

    return routes


def get_connections():

    output = run_command([
        "ss", "-t", "-u", "-a"
    ])

    if not output:
        return []

    with open("data/connections.txt", "w") as file:
        file.write(output)

    return output


def main():

    print("\n===== SENTINELAI NETWORK DISCOVERY =====")

    print("\n[NETWORK INTERFACES]")

    interfaces = get_interfaces()

    for interface in interfaces:
        print(
            interface["ifname"],
            interface["operstate"]
        )

    print("\n[IP ADDRESSES]")

    addresses = get_ip_addresses()

    for interface in addresses:

        print(f"\nInterface: {interface['ifname']}")

        for address in interface.get("addr_info", []):

            print(
                address["family"],
                address["local"]
            )

    print("\n[ROUTING TABLE]")

    routes = get_routes()

    for route in routes:
        print(route)

    print("\n[NETWORK CONNECTIONS]")

    connections = get_connections()

    result = run_command(['cat','./data/connections.txt'])
    print(result)

    print("\n===== DISCOVERY COMPLETED =====")


if __name__ == "__main__":
    main()