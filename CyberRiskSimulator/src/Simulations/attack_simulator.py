"""
simulator.py

Runs the correct attack simulation.
"""


from Simulations.phishing import run_phishing_simulation
from Simulations.ransomware import run_ransomware_simulation
from Simulations.sql_injection import run_sql_injection_simulation
from Simulations.insider_threat import run_insider_simulation



def run_simulation(threat):


    name = threat["name"]


    if name == "Phishing Attack":

        run_phishing_simulation(
            threat
        )


    elif name == "Ransomware":

        run_ransomware_simulation(
            threat
        )


    elif name == "SQL Injection":

        run_sql_injection_simulation(
            threat
        )


    elif name == "Insider Threat":

        run_insider_simulation(
            threat
        )


    else:

        print(
            "No simulation available."
        )