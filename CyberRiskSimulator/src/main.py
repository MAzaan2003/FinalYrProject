"""
main.py

Cyber Risk Simulator entry point.
"""

from Database.database import create_database

from Authentication.register import register
from Authentication.login import login

from Organisation.Organisation import collect_organisation_details
from Organisation.hardware_inventory import collect_hardware_inventory
from Organisation.software_inventory import collect_software_inventory

from Questionaire.secuirty_questions import ask_security_questions

from Questionaire.Responses import (
    create_assessment_data,
    display_assessment_summary
)

from Risk_engine.threat_identifier import identify_main_threat

from Simulations.attack_simulator import run_simulation

from Reports.report_generator import generate_report


def main():
    """
    Main menu.
    """

    create_database()

    while True:

        print("\n")
        print("=" * 60)
        print("          CYBER RISK SIMULATOR")
        print("=" * 60)

        print("""
1. Register
2. Login
3. Exit
""")

        choice = input("Choose option: ")

        if choice == "1":

            register()

        elif choice == "2":

            user = login()

            if user:
                assessment_menu(user)

        elif choice == "3":

            print("\nClosing simulator...")
            break

        else:

            print("\nInvalid choice.")


def assessment_menu(user):
    """
    User dashboard.
    """

    while True:

        print("\n")
        print("=" * 60)
        print("              USER DASHBOARD")
        print("=" * 60)

        print(f"Logged in as: {user['username']}")

        print("""
1. Start Risk Assessment
2. Logout
""")

        option = input("Choose option: ")

        if option == "1":

            run_assessment()

        elif option == "2":

            print("\nLogging out...")
            break

        else:

            print("\nInvalid option.")


def run_assessment():
    """
    Runs the complete cyber risk assessment.
    """

    print("\nStarting Cyber Risk Assessment...\n")

    # Collect organisation information
    organisation = collect_organisation_details()

    # Collect hardware inventory
    hardware = collect_hardware_inventory()

    # Collect software inventory
    software = collect_software_inventory()

    # Collect security questionnaire
    security = ask_security_questions()

    # Combine all collected information
    assessment = create_assessment_data(
        organisation,
        hardware,
        software,
        security
    )

    # Display summary
    display_assessment_summary(assessment)

    print("\nAnalysing organisation...\n")

    # Identify the highest risk threat
    threat = identify_main_threat(assessment)

    print("\n")
    print("=" * 60)
    print("         PRIMARY THREAT IDENTIFIED")
    print("=" * 60)

    print(f"Threat: {threat['name']}")
    print(f"Risk Level: {threat['risk_level']}")
    print(f"Risk Score: {threat['score']}%")

    print("\nReasons:")

    for reason in threat["reasons"]:
        print(f"- {reason}")

    # Run the relevant attack simulation
    run_simulation(threat)

    # Generate report
    report = generate_report(
        assessment,
        threat
    )

    print("\n")
    print(f"Report saved as: {report}")


if __name__ == "__main__":
    main()