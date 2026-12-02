"""
responses.py

Combines organisation,
hardware, software and security data.
"""


def create_assessment_data(

        organisation,

        hardware,

        software,

        security):


    assessment = {}


    assessment.update(
        organisation
    )


    assessment.update(
        hardware
    )


    assessment.update(
        software
    )


    assessment.update(
        security
    )


    return assessment