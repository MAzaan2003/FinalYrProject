"""
threat_identifier.py

Identifies the most likely cyber threat
based on organisation information.
"""


from Risk_engine.risk_calculator import calculate_risk



def identify_main_threat(organisation):


    threats = []


    # ==========================
    # PHISHING
    # ==========================

    score = 0
    reasons = []


    if organisation.get("microsoft365"):

        score += 30

        reasons.append(
            "Microsoft 365 is used"
        )


    if organisation.get("remote_workers"):

        score += 25

        reasons.append(
            "Remote workers exist"
        )


    if not organisation.get("mfa_enabled"):

        score += 30

        reasons.append(
            "MFA is disabled"
        )


    if not organisation.get("employee_training"):

        score += 15

        reasons.append(
            "No employee security training"
        )


    threats.append({

        "name": "Phishing Attack",

        "score": score,

        "reasons": reasons

    })



    # ==========================
    # RANSOMWARE
    # ==========================

    score = 0
    reasons = []


    if organisation.get("servers",0) > 0:

        score += 30

        reasons.append(
            "Servers detected"
        )


    if not organisation.get("backup_tested"):

        score += 35

        reasons.append(
            "Backups are not tested"
        )


    if organisation.get("operating_system") == "Windows":

        score += 20

        reasons.append(
            "Windows systems detected"
        )


    threats.append({

        "name": "Ransomware",

        "score": score,

        "reasons": reasons

    })



    # ==========================
    # SQL INJECTION
    # ==========================

    score = 0
    reasons = []


    if organisation.get("sql_database"):

        score += 40

        reasons.append(
            "SQL database detected"
        )


    if organisation.get("public_web_server"):

        score += 40

        reasons.append(
            "Public web server detected"
        )


    threats.append({

        "name": "SQL Injection",

        "score": score,

        "reasons": reasons

    })


    # ==========================
    # SELECT HIGHEST THREAT
    # ==========================


    highest_threat = max(

        threats,

        key=lambda x: x["score"]

    )


    risk = calculate_risk(

        highest_threat["score"],

        1

    )


    highest_threat["risk_level"] = risk["level"]


    return highest_threat