"""
register.py

Handles new user registration.
"""

from Database.database import add_user


def register():

    print("\n")
    print("=" * 50)
    print("          USER REGISTRATION")
    print("=" * 50)


    username = input(
        "Enter username: "
    )


    email = input(
        "Enter email: "
    )


    password = input(
        "Enter password: "
    )


    try:

        add_user(
            username,
            email,
            password
        )


        print(
            "\nAccount created successfully!"
        )


    except Exception as error:

        print(
            "\nRegistration failed:"
        )

        print(error)