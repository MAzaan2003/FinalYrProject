"""
phishing.py

Phishing attack simulation.
"""


def run_phishing_simulation(threat):

    print("\n")
    print("=" * 60)
    print("          PHISHING ATTACK SIMULATION")
    print("=" * 60)


    print("""
Scenario:

An employee receives an email
appearing to be from Microsoft.

The email states:

"Your account password has expired.
Click here to verify your account."

The employee clicks the link.

The attacker captures login details.

""")


    print("Attack Analysis:")

    print(
        "Risk Level:",
        threat["risk_level"]
    )


    print(
        "Likelihood:",
        str(threat["score"]) + "%"
    )


    print("\nReasons:")

    for reason in threat["reasons"]:

        print("-", reason)


    print("\nImpact:")

    print("""
- Account compromise
- Data exposure
- Unauthorised access
""")


    print("Recommendations:")

    print("""
✓ Enable MFA
✓ Provide employee training
✓ Use email filtering
✓ Monitor login activity
""")