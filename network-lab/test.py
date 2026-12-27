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
        print(f"Command failed : {error}")
        return None

def get_interfaces():

    output = run_command([
        "ip", "-j", "-details", "link", "show"
    ])

    if not output:
        return []

    interfaces = json.loads(output)

    with open("data/interface.json","w") as file:
        json.dump(interfaces,file,indent=4)

    return interfaces


result=get_interfaces()
print(result)