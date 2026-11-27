import sqlite3

DB_NAME = "security.db"


def create_database():
    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ip TEXT,
            username TEXT,
            event TEXT,
            threat TEXT,
            severity TEXT,
            risk_score INTEGER,
            status TEXT
        )
    """)

    connection.commit()
    connection.close()


def insert_alert(
    timestamp,
    ip,
    username,
    event,
    threat,
    severity,
    risk_score
):
    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO alerts
        (timestamp, ip, username, event, threat, severity, risk_score, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        timestamp,
        ip,
        username,
        event,
        threat,
        severity,
        risk_score,
        "NEW"
    ))

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("Database created successfully.")