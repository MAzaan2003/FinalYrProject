"""
insider_threat.py

Insider threat simulation.
"""


def run_insider_simulation(threat):

    print("\n")
    print("=" * 60)
    print("          INSIDER THREAT SIMULATION")
    print("=" * 60)


    print("""
Scenario:

A legitimate employee abuses
their access privileges.

Sensitive information is copied
and removed from the organisation.
""")


    print("Risk Level:", threat["risk_level"])


    print("\nRecommendations:")

    print("""
✓ Apply least privilege access
✓ Monitor user activity
✓ Review permissions regularly
""")