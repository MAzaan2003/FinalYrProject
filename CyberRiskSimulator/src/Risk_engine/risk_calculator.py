"""
risk_calculator.py

Calculates threat risk scores.
"""


from Risk_engine.risk_levels import get_risk_level



def calculate_risk(likelihood, impact):

    """
    Risk formula:

    Likelihood x Impact

    Maximum score = 100
    """


    score = likelihood * impact


    if score > 100:

        score = 100


    level = get_risk_level(score)


    return {

        "score": score,

        "level": level

    }