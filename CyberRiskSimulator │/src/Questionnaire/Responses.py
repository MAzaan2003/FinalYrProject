"""
responses.py

Handles storing and managing assessment responses.
"""


def create_assessment_data(
        organisation,
        hardware,
        software,
        security):

    """
    Combines all assessment information
    into one dataset for threat analysis.
    """


    assessment = {}


    # Organisation information

    assessment.update(
        organisation
    )


    # Hardware information

    assessment.update(
        hardware
    )


    # Software information

    assessment.update(
        software
    )


    # Security information

    assessment.update(
        security
    )


    return assessment



def display_assessment_summary(data):

    """
    Displays collected information
    before threat analysis.
    """


    print("\n")
    print("=" * 60)
    print("          ASSESSMENT SUMMARY")
    print("=" * 60)


    for key, value in data.items():

        print(
            f"{key}: {value}"
        )