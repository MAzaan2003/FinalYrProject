"""
Responses.py

Stores and displays assessment data.
"""


def create_assessment_data(
    organisation,
    hardware,
    software,
    security
):
    """
    Combines all assessment information into one dictionary.
    """

    assessment = {}

    assessment.update(organisation)
    assessment.update(hardware)
    assessment.update(software)
    assessment.update(security)

    return assessment


def display_assessment_summary(data):
    """
    Displays all collected assessment information.
    """

    print("\n")
    print("=" * 60)
    print("          ASSESSMENT SUMMARY")
    print("=" * 60)

    print(f"Organisation: {data.get('name')}")
    print(f"Industry: {data.get('industry')}")
    print(f"Employees: {data.get('employees')}")
    print(f"Offices: {data.get('offices')}")

    print("\nHardware")
    print(f"Desktops: {data.get('desktops')}")
    print(f"Laptops: {data.get('laptops')}")
    print(f"Servers: {data.get('servers')}")
    print(f"Routers: {data.get('routers')}")
    print(f"Switches: {data.get('switches')}")
    print(f"Firewalls: {data.get('firewalls')}")
    print(f"Wireless Access Points: {data.get('wireless_access_points')}")
    print(f"Printers: {data.get('printers')}")

    print("\nSoftware")
    print(f"Operating System: {data.get('operating_system')}")
    print(f"Microsoft 365: {data.get('microsoft365')}")
    print(f"Cloud Provider: {data.get('cloud_provider')}")
    print(f"SQL Database: {data.get('sql_database')}")
    print(f"Public Web Server: {data.get('public_web_server')}")
    print(f"Remote Workers: {data.get('remote_workers')}")

    print("\nSecurity Controls")
    print(f"MFA Enabled: {data.get('mfa_enabled')}")
    print(f"Antivirus: {data.get('antivirus')}")
    print(f"Firewall Enabled: {data.get('firewall_enabled')}")
    print(f"VPN: {data.get('vpn')}")
    print(f"Backups: {data.get('backup_solution')}")
    print(f"Backups Tested: {data.get('backup_tested')}")
    print(f"Employee Training: {data.get('employee_training')}")
    print(f"Password Policy: {data.get('password_policy')}")