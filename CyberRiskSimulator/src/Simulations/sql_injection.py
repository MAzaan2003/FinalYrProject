"""
sql_injection.py

SQL Injection attack simulation.
"""


def run_sql_injection_simulation(threat):
    """
    Simulates a SQL Injection attack.
    """

    print("\n")
    print("=" * 60)
    print("          SQL INJECTION SIMULATION")
    print("=" * 60)

    print("""
Scenario:
A company hosts a public web application that connects
to a SQL database.

An attacker discovers that the login form does not
properly validate user input.

The attacker enters malicious SQL code into the login field,
allowing them to bypass authentication and access sensitive
customer records.
""")

    print("\nThreat Information")
    print("-------------------")
    print(f"Threat: {threat['name']}")
    print(f"Risk Level: {threat['risk_level']}")
    print(f"Risk Score: {threat['score']}%")

    print("\nReasons:")
    for reason in threat["reasons"]:
        print(f"- {reason}")

    print("\nPotential Impact:")
    print("- Exposure of confidential customer information")
    print("- Loss of data integrity")
    print("- Regulatory and legal consequences")
    print("- Financial loss")
    print("- Damage to organisational reputation")

    print("\nRecommendations:")
    print("- Use parameterised SQL queries (prepared statements)")
    print("- Validate and sanitise all user input")
    print("- Perform regular vulnerability assessments")
    print("- Apply least-privilege access to database accounts")
    print("- Keep web applications and databases patched")
    