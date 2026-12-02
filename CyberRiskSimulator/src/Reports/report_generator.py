"""
report_generator.py

Creates cybersecurity assessment reports.
"""


from datetime import datetime



def generate_report(

        organisation,

        threat,

        filename="Cyber_Risk_Report.txt"

):


    """
    Generates a text-based cyber risk report.
    """


    report = ""


    report += "=" * 70 + "\n"

    report += "          CYBER RISK ASSESSMENT REPORT\n"

    report += "=" * 70 + "\n\n"



    # Date

    report += "Assessment Date:\n"

    report += str(
        datetime.now()
    )

    report += "\n\n"



    # Organisation

    report += "-" * 70 + "\n"

    report += "ORGANISATION INFORMATION\n"

    report += "-" * 70 + "\n\n"


    report += f"Organisation: {organisation.get('name')}\n"

    report += f"Industry: {organisation.get('industry')}\n"

    report += f"Employees: {organisation.get('employees')}\n"

    report += f"Offices: {organisation.get('offices')}\n\n"



    # Technology

    report += "-" * 70 + "\n"

    report += "TECHNOLOGY PROFILE\n"

    report += "-" * 70 + "\n\n"


    report += f"Laptops: {organisation.get('laptops')}\n"

    report += f"Desktops: {organisation.get('desktops')}\n"

    report += f"Servers: {organisation.get('servers')}\n"

    report += f"Operating System: {organisation.get('operating_system')}\n"

    report += f"Cloud Services: {organisation.get('cloud_provider')}\n\n"



    # Threat

    report += "-" * 70 + "\n"

    report += "PRIMARY THREAT IDENTIFIED\n"

    report += "-" * 70 + "\n\n"


    report += f"Threat: {threat['name']}\n"

    report += f"Risk Level: {threat['risk_level']}\n"

    report += f"Risk Score: {threat['score']}%\n\n"



    report += "Reasons:\n"


    for reason in threat["reasons"]:

        report += f"- {reason}\n"



    report += "\n"



    # Recommendations

    report += "-" * 70 + "\n"

    report += "SECURITY RECOMMENDATIONS\n"

    report += "-" * 70 + "\n\n"


    recommendations = get_recommendations(

        threat["name"]

    )


    for item in recommendations:

        report += f"- {item}\n"



    report += "\n"

    report += "=" * 70 + "\n"

    report += "END OF REPORT\n"

    report += "=" * 70



    # Save file

    with open(

        filename,

        "w",

        encoding="utf-8"

    ) as file:


        file.write(
            report
        )



    return filename





def get_recommendations(threat):


    """
    Returns security recommendations
    based on identified threat.
    """


    if threat == "Phishing Attack":


        return [

            "Enable Multi-Factor Authentication",

            "Provide employee phishing awareness training",

            "Use email filtering systems",

            "Monitor suspicious login attempts"

        ]



    elif threat == "Ransomware":


        return [

            "Test backups regularly",

            "Patch operating systems",

            "Use endpoint protection",

            "Segment critical systems"

        ]



    elif threat == "SQL Injection":


        return [

            "Use prepared SQL statements",

            "Validate user input",

            "Perform penetration testing",

            "Restrict database permissions"

        ]



    elif threat == "Insider Threat":


        return [

            "Apply least privilege access",

            "Monitor user activity",

            "Review account permissions"

        ]



    else:


        return [

            "Perform regular security assessments"

        ]