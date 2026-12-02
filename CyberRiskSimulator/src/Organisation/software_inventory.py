"""
hardware_inventory.py

Collects hardware assets
within an organisation.
"""


def collect_hardware_inventory():

    print("\n")
    print("=" * 60)
    print("          HARDWARE INVENTORY")
    print("=" * 60)


    hardware = {}


    hardware["desktops"] = int(
        input(
            "Number of desktop computers: "
        )
    )


    hardware["laptops"] = int(
        input(
            "Number of laptops: "
        )
    )


    hardware["servers"] = int(
        input(
            "Number of servers: "
        )
    )


    hardware["routers"] = int(
        input(
            "Number of routers: "
        )
    )


    hardware["switches"] = int(
        input(
            "Number of network switches: "
        )
    )


    hardware["firewalls"] = int(
        input(
            "Number of firewalls: "
        )
    )


    hardware["wireless_access_points"] = int(
        input(
            "Number of wireless access points: "
        )
    )


    hardware["printers"] = int(
        input(
            "Number of printers: "
        )
    )


    return hardware