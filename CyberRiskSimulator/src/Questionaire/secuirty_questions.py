"""
security_questions.py

Collects cybersecurity control information.
"""


def ask_security_questions():

    print("\n")
    print("=" * 60)
    print("          SECURITY QUESTIONNAIRE")
    print("=" * 60)


    security = {}


    security["mfa_enabled"] = ask_yes_no(
        "Do you use Multi-Factor Authentication (MFA)?"
    )


    security["antivirus"] = ask_yes_no(
        "Is antivirus installed on all devices?"
    )


    security["firewall_enabled"] = ask_yes_no(
        "Is a firewall enabled?"
    )


    security["vpn"] = ask_yes_no(
        "Do employees use a VPN for remote access?"
    )


    security["backup_solution"] = ask_yes_no(
        "Are backups performed regularly?"
    )


    security["backup_tested"] = ask_yes_no(
        "Are backups tested regularly?"
    )


    security["employee_training"] = ask_yes_no(
        "Do employees receive cybersecurity training?"
    )


    security["password_policy"] = ask_yes_no(
        "Does the organisation enforce password policies?"
    )


    return security



def ask_yes_no(question):

    while True:

        answer = input(
            f"\n{question}\n(yes/no): "
        ).lower()


        if answer == "yes":

            return True


        elif answer == "no":

            return False


        else:

            print(
                "Please enter yes or no."
            )