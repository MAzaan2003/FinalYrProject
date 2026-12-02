"""
risk_levels.py

Converts risk scores into
Low, Medium and High categories.
"""


def get_risk_level(score):

    if score >= 75:

        return "HIGH"


    elif score >= 40:

        return "MEDIUM"


    else:

        return "LOW"