"""
login.py

Handles user authentication.
"""

from Database.database import login_user



def login():

    print("\n")
    print("=" * 50)
    print("              LOGIN")
    print("=" * 50)


    email = input(
        "Email: "
    )


    password = input(
        "Password: "
    )


    user = login_user(
        email,
        password
    )


    if user:


        print(
            "\nLogin successful!"
        )


        return {

            "user_id": user[0],

            "username": user[1],

            "email": user[2]

        }


    else:


        print(
            "\nInvalid email or password."
        )


        return None