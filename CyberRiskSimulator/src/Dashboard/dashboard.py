"""
dashboard.py

Main user dashboard for the Cyber Risk Simulator.
"""


def show_dashboard(user):

    while True:

        print("\n")
        print("=" * 60)
        print("              CYBER RISK DASHBOARD")
        print("=" * 60)


        print(
            f"Welcome, {user['username']}"
        )


        print("\n")

        print("1. Start New Organisation Assessment")

        print("2. View Previous Assessments")

        print("3. View Reports")

        print("4. View Profile")

        print("5. Logout")


        print("\n")


        choice = input(
            "Select option: "
        )


        if choice == "1":

            print(
                "\nStarting new assessment..."
            )

            # Organisation module will connect here later

            break


        elif choice == "2":

            print(
                "\nAssessment history coming soon..."
            )


        elif choice == "3":

            print(
                "\nReports module coming soon..."
            )


        elif choice == "4":

            view_profile(user)


        elif choice == "5":

            print(
                "\nLogging out..."
            )

            break


        else:

            print(
                "\nInvalid option."
            )



def view_profile(user):

    print("\n")
    print("=" * 40)
    print("             USER PROFILE")
    print("=" * 40)


    print(
        "Username:",
        user["username"]
    )


    print(
        "Email:",
        user["email"]
    )