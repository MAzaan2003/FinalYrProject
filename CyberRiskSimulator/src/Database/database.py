"""
database.py

Handles all SQLite database operations for the
Cyber Risk Simulator.
"""

import sqlite3

DATABASE_NAME = "cyber_risk.db"


# =====================================================
# CONNECTION
# =====================================================

def get_connection():
    """
    Returns a connection to the SQLite database.
    """
    return sqlite3.connect(DATABASE_NAME)


# =====================================================
# CREATE DATABASE
# =====================================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    # -------------------------
    # USERS
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        user_id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL
    )
    """)

    # -------------------------
    # ORGANISATIONS
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS organisations(

        organisation_id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        industry TEXT,

        employees INTEGER,

        offices INTEGER,

        desktops INTEGER,

        laptops INTEGER,

        servers INTEGER,

        routers INTEGER,

        switches INTEGER,

        firewalls INTEGER,

        wireless_access_points INTEGER,

        printers INTEGER,

        operating_system TEXT,

        microsoft365 INTEGER,

        cloud_provider TEXT,

        sql_database INTEGER,

        public_web_server INTEGER,

        mfa_enabled INTEGER,

        antivirus INTEGER,

        firewall_enabled INTEGER,

        vpn INTEGER,

        backup_solution INTEGER,

        backup_tested INTEGER,

        employee_training INTEGER,

        remote_workers INTEGER
    )
    """)

    # -------------------------
    # ASSESSMENTS
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assessments(

        assessment_id INTEGER PRIMARY KEY AUTOINCREMENT,

        organisation_id INTEGER,

        overall_score INTEGER,

        overall_risk TEXT,

        assessment_date TEXT,

        FOREIGN KEY(organisation_id)

        REFERENCES organisations(organisation_id)
    )
    """)

    # -------------------------
    # THREATS
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS threats(

        threat_id INTEGER PRIMARY KEY AUTOINCREMENT,

        assessment_id INTEGER,

        threat_name TEXT,

        likelihood INTEGER,

        impact INTEGER,

        risk_score INTEGER,

        reason TEXT,

        FOREIGN KEY(assessment_id)

        REFERENCES assessments(assessment_id)
    )
    """)

    # -------------------------
    # QUESTION RESPONSES
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS responses(

        response_id INTEGER PRIMARY KEY AUTOINCREMENT,

        assessment_id INTEGER,

        question TEXT,

        answer TEXT,

        FOREIGN KEY(assessment_id)

        REFERENCES assessments(assessment_id)
    )
    """)

    conn.commit()
    conn.close()


# =====================================================
# USER FUNCTIONS
# =====================================================

def add_user(username, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users
        (username, email, password)

        VALUES (?, ?, ?)
        """,
        (username, email, password)
    )

    conn.commit()
    conn.close()


def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *

        FROM users

        WHERE email = ?

        AND password = ?
        """,
        (email, password)
    )

    user = cursor.fetchone()

    conn.close()

    return user


# =====================================================
# ORGANISATION FUNCTIONS
# =====================================================

def save_organisation(data):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO organisations(

        name,
        industry,
        employees,
        offices,
        desktops,
        laptops,
        servers,
        routers,
        switches,
        firewalls,
        wireless_access_points,
        printers,
        operating_system,
        microsoft365,
        cloud_provider,
        sql_database,
        public_web_server,
        mfa_enabled,
        antivirus,
        firewall_enabled,
        vpn,
        backup_solution,
        backup_tested,
        employee_training,
        remote_workers

        )

        VALUES(

        ?,?,?,?,?,?,
        ?,?,?,?,?,?,
        ?,?,?,?,?,?,
        ?,?,?,?,?,?,
        ?

        )
        """,
        data
    )

    organisation_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return organisation_id


# =====================================================
# ASSESSMENT FUNCTIONS
# =====================================================

def save_assessment(

        organisation_id,

        score,

        risk,

        date):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO assessments(

        organisation_id,

        overall_score,

        overall_risk,

        assessment_date

        )

        VALUES (?, ?, ?, ?)
        """,
        (

            organisation_id,

            score,

            risk,

            date

        )
    )

    assessment_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return assessment_id


# =====================================================
# RESPONSE FUNCTIONS
# =====================================================

def save_response(

        assessment_id,

        question,

        answer):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO responses(

        assessment_id,

        question,

        answer

        )

        VALUES (?, ?, ?)
        """,
        (

            assessment_id,

            question,

            answer

        )
    )

    conn.commit()

    conn.close()


# =====================================================
# THREAT FUNCTIONS
# =====================================================

def save_threat(

        assessment_id,

        threat_name,

        likelihood,

        impact,

        risk_score,

        reason):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO threats(

        assessment_id,

        threat_name,

        likelihood,

        impact,

        risk_score,

        reason

        )

        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (

            assessment_id,

            threat_name,

            likelihood,

            impact,

            risk_score,

            reason

        )
    )

    conn.commit()

    conn.close()