"""
models.py

Data models for the Cyber Risk Simulator.
"""

from dataclasses import dataclass, field
from typing import Dict


# =====================================================
# USER
# =====================================================

@dataclass
class User:
    user_id: int | None = None
    username: str = ""
    email: str = ""
    password: str = ""


# =====================================================
# ORGANISATION
# =====================================================

@dataclass
class Organisation:
    organisation_id: int | None = None

    # Basic Information
    name: str = ""
    industry: str = ""
    employees: int = 0
    offices: int = 1

    # Hardware Inventory
    desktops: int = 0
    laptops: int = 0
    servers: int = 0
    routers: int = 0
    switches: int = 0
    firewalls: int = 0
    wireless_access_points: int = 0
    printers: int = 0

    # Software Inventory
    operating_system: str = ""
    microsoft365: bool = False
    cloud_provider: str = ""
    sql_database: bool = False
    public_web_server: bool = False

    # Security Controls
    mfa_enabled: bool = False
    antivirus: bool = False
    firewall_enabled: bool = False
    vpn: bool = False
    backup_solution: bool = False
    backup_tested: bool = False
    employee_training: bool = False
    remote_workers: bool = False


# =====================================================
# THREAT
# =====================================================

@dataclass
class Threat:
    name: str
    likelihood: int = 0
    impact: int = 0
    risk_score: int = 0
    reasons: list[str] = field(default_factory=list)


# =====================================================
# ASSESSMENT
# =====================================================

@dataclass
class Assessment:
    assessment_id: int | None = None
    organisation_id: int | None = None

    overall_score: int = 0
    overall_risk: str = ""

    threats: Dict[str, Threat] = field(default_factory=dict)
    