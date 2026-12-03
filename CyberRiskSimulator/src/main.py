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



def main():


    # Create database

    create_database()



    while True:


        print("\n")
        print("=" * 50)
        print("       CYBER RISK SIMULATOR")
        print("=" * 50)


        print("""
1. Register

2. Login

3. Exit
""")


        choice = input(
            "Choose option: "
        )



        if choice == "1":

            register()



        elif choice == "2":

            user = login()


            if user:

                assessment_menu(user)



        elif choice == "3":

            print(
                "Closing simulator..."
            )

            break



        else:

            print(
                "Invalid choice."
            )





def assessment_menu(user):


    while True:


        print("\n")
        print("=" * 50)
        print("          USER DASHBOARD")
        print("=" * 50)


        print(
            f"Logged in as: {user['username']}"
        )


        print("""
1. Start Risk Assessment

2. Logout
""")


        option = input(
            "Choose option: "
        )



        if option == "1":


            run_assessment()



        elif option == "2":


            break



        else:

            print(
                "Invalid option."
            )





def run_assessment():


    print("\nStarting assessment...")


    # Step 1
    organisation = collect_organisation_details()



    # Step 2
    hardware = collect_hardware_inventory()



    # Step 3
    software = collect_software_inventory()



    # Step 4
    security = ask_security_questions()



    # Combine information

    assessment = create_assessment_data(

        organisation,

        hardware,

        software,

        security

    )


    display_assessment_summary(
        assessment
    )


    print("\nAnalysing threats...")



    # Identify ONE highest threat

    threat = identify_main_threat(

        assessment

    )



    print("\n")
    print("=" * 50)
    print("       PRIMARY THREAT IDENTIFIED")
    print("=" * 50)



    print(
        "Threat:",
        threat["name"]
    )


    print(
        "Risk:",
        threat["risk_level"]
    )


    print(
        "Score:",
        threat["score"],
        "%"
    )


    print("\nReasons:")


    for reason in threat["reasons"]:

        print(
            "-",
            reason
        )



    # Start simulation

    run_simulation(
        threat
    )





if __name__ == "__main__":

    main()