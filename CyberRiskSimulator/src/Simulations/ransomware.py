"""
ransomware.py

Ransomware attack simulation.
"""


def run_ransomware_simulation(threat):

    print("\n")
    print("=" * 60)
    print("          RANSOMWARE SIMULATION")
    print("=" * 60)


    print("""
Scenario:

An attacker gains access to a company
server through a vulnerable account.

Malware spreads through the network.

Files become encrypted.

A ransom message appears.

""")


    print("Risk Level:", threat["risk_level"])

    print(
        "Likelihood:",
        str(threat["score"]) + "%"
    )


    print("\nReasons:")

    for reason in threat["reasons"]:

        print("-", reason)


    print("\nImpact:")

    print("""
- Business interruption
- Loss of important files
- Financial damage
""")


    print("Recommendations:")

    print("""
✓ Test backups regularly
✓ Patch systems
✓ Use endpoint protection
✓ Segment networks
""")