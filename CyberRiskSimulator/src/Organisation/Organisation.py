"""
organisation.py

Collects organisation information
for the cyber risk assessment.
"""


def collect_organisation_details():

    print("\n")
    print("=" * 60)
    print("          ORGANISATION DETAILS")
    print("=" * 60)


    organisation = {}


    organisation["name"] = input(
        "Organisation name: "
    )


    print("\nIndustries:")
    print("1. Finance")
    print("2. Healthcare")
    print("3. Education")
    print("4. Retail")
    print("5. Manufacturing")


    industry_choice = input(
        "Select industry: "
    )


    industries = {

        "1": "Finance",
        "2": "Healthcare",
        "3": "Education",
        "4": "Retail",
        "5": "Manufacturing"

    }


    organisation["industry"] = industries.get(
        industry_choice,
        "Other"
    )


    organisation["employees"] = int(
        input(
            "Number of employees: "
        )
    )


    organisation["offices"] = int(
        input(
            "Number of offices: "
        )
    )


    return organisation