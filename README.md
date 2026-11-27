# 🛡️ Cloud-Based Security Monitoring and Threat Detection System

## 📌 Project Overview

The **Cloud-Based Security Monitoring and Threat Detection System** is a Python-based cybersecurity project designed to monitor login activities, maintain security logs, detect suspicious activities, and identify potential security threats.

The system uses Flask for login authentication, Python for threat detection, SQLite for storing security alerts, Streamlit for visualizing security data, and AWS S3 for optional cloud log storage.

## 🎯 Objectives

- Monitor user login activities.
- Record successful and failed login attempts.
- Detect possible brute-force attacks.
- Identify suspicious requests and excessive requests.
- Store security alerts in an SQLite database.
- Display security statistics through an interactive dashboard.
- Support uploading security logs to AWS S3.

## ✨ Features

1. **Secure Login Monitoring**
   - Flask-based login application.
   - Records successful and failed login attempts.
   - Stores IP address, username, timestamp, and event details.

2. **Security Log Management**
   - Automatically generates security log files.
   - Maintains login history in JSON format.

3. **Threat Detection**
   - Detects possible brute-force attacks.
   - Identifies suspicious requests.
   - Detects excessive requests from IP addresses.
   - Assigns severity levels based on risk scores.

4. **Database Management**
   - Uses SQLite database.
   - Stores security alerts and threat information.

5. **Interactive Security Dashboard**
   - Displays total security alerts.
   - Shows critical, high, and medium alerts.
   - Provides threat distribution charts.
   - Displays IP address analysis.
   - Shows recent security alerts.

6. **Cloud Integration**
   - Supports uploading security logs to AWS S3 using Boto3.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Login web application |
| Streamlit | Interactive dashboard |
| SQLite | Database management |
| Pandas | Data processing |
| Plotly | Data visualization |
| Boto3 | AWS S3 integration |
| JSON | Security log storage |

## 📂 Project Structure

```text
CS-Mini-Project/
│
├── app.py
│   └── Flask login application
│
├── detector.py
│   └── Security threat detection
│
├── database.py
│   └── SQLite database operations
│
├── dashboard.py
│   └── Security monitoring dashboard
│
├── cloud_upload.py
│   └── AWS S3 log upload
│
├── security.db
│   └── SQLite database (generated locally)
│
├── logs/
│   └── security_logs.json
│
├── requirements.txt
│
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/kommuridheerajsai/CS-Mini-Project-.git
```

### Step 2: Open the Project Folder

```bash
cd CS-Mini-Project-
```

### Step 3: Install Required Libraries

```bash
py -m pip install flask streamlit pandas plotly boto3
```

### Step 4: Run the Flask Application

```bash
py app.py
```

Open your browser:

http://127.0.0.1:5000

### Step 5: Run the Threat Detection Module

Open another terminal and execute:

```bash
py detector.py
```

This analyzes the generated security logs and stores detected threats in the SQLite database.

### Step 6: Run the Security Dashboard

Open another terminal and execute:

```bash
py -m streamlit run dashboard.py
```

Open the dashboard:

http://localhost:8501

## 🔑 Demo Login Credentials

The current Flask application uses hardcoded demo credentials.

| Field | Value |
|---|---|
| Username | admin |
| Password | admin123 |

**Note:** These are demonstration credentials, not production-secure authentication credentials.

## 🚨 Threat Detection Logic

The system identifies security threats using the following rules:

| Security Event | Detection Condition |
|---|---|
| Brute Force Attack | 5 or more failed login attempts from an IP |
| High Brute Force Activity | 10 or more failed login attempts |
| Suspicious Request | Access to suspicious request endpoint |
| Excessive Requests | 20 or more tracked requests from an IP |

### Severity Classification

| Risk Score | Severity |
|---|---|
| 0–29 | LOW |
| 30–59 | MEDIUM |
| 60–79 | HIGH |
| 80–100 | CRITICAL |

## ☁️ AWS S3 Integration

The project includes an optional AWS S3 integration using Boto3.

Before using it:

1. Configure your AWS credentials.
2. Create an AWS S3 bucket.
3. Replace the placeholder bucket name in `cloud_upload.py`.
4. Run:

```bash
py cloud_upload.py
```

The security log file will be uploaded to the configured S3 bucket.

## 📊 Expected Output

The project provides:

- Login success and failure messages.
- Security activity logs.
- Brute-force attack alerts.
- Suspicious request alerts.
- Threat severity classification.
- Interactive security monitoring dashboard.
- IP address and risk score analysis.

## 🔮 Future Enhancements

- User registration and password management.
- Role-based authentication.
- Protected admin dashboard.
- Real-time security monitoring.
- Email notifications for critical alerts.
- Advanced machine learning-based threat detection.
- Improved cloud security integration.

## 🎓 Project Information

**Project Name:** Cloud-Based Security Monitoring and Threat Detection System

**Project Type:** Computer Science Mini Project

**Programming Language:** Python

**Domain:** Cybersecurity and Cloud Computing

## 👨‍💻 Author

**GitHub:** [kommuridheerajsai](https://github.com/kommuridheerajsai)
