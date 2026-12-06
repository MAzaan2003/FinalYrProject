"""
software_inventory.py

Collects software and technology
information for the organisation.
"""


def collect_software_inventory():

    print("\n")
    print("=" * 60)
    print("          SOFTWARE INVENTORY")
    print("=" * 60)

    software = {}

    print("\nOperating Systems")
    print("1. Windows")
    print("2. Linux")
    print("3. macOS")

    os_choice = input("Select operating system: ")

    operating_systems = {
        "1": "Windows",
        "2": "Linux",
        "3": "macOS"
    }

    software["operating_system"] = operating_systems.get(
        os_choice,
        "Unknown"
    )

    software["microsoft365"] = (
        input("Do you use Microsoft 365? (yes/no): ").lower() == "yes"
    )

    software["cloud_provider"] = input(
        "Cloud Provider (AWS/Azure/Google/None): "
    )

    software["sql_database"] = (
        input("Do you use a SQL Database? (yes/no): ").lower() == "yes"
    )

    software["public_web_server"] = (
        input("Do you have a public web server? (yes/no): ").lower() == "yes"
    )

    software["remote_workers"] = (
        input("Do employees work remotely? (yes/no): ").lower() == "yes"
    )

    return software