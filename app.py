from flask import Flask, request, render_template_string, redirect
import json
import os
from datetime import datetime

app = Flask(__name__)

LOG_FILE = "logs/security_logs.json"

os.makedirs("logs", exist_ok=True)

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w") as file:
        json.dump([], file)


def write_log(event, username="", status=""):
    logs = []

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as file:
            try:
                logs = json.load(file)
            except:
                logs = []

    log = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ip": request.remote_addr,
        "username": username,
        "event": event,
        "status": status,
        "path": request.path
    }

    logs.append(log)

    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)


LOGIN_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Secure Login</title>

    <style>
        body {
            font-family: Arial;
            background: #f2f2f2;
            text-align: center;
            padding-top: 100px;
        }

        .box {
            background: white;
            width: 350px;
            margin: auto;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px #aaa;
        }

        input {
            width: 90%;
            padding: 12px;
            margin: 10px;
        }

        button {
            padding: 12px 30px;
            background: black;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>

<body>

<div class="box">

<h2>Secure Application</h2>

<form method="POST">

<input
    type="text"
    name="username"
    placeholder="Username"
    required
>

<input
    type="password"
    name="password"
    placeholder="Password"
    required
>

<button type="submit">Login</button>

</form>

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # Demo credentials
        if username == "admin" and password == "admin123":

            write_log(
                "LOGIN_SUCCESS",
                username,
                "SUCCESS"
            )

            return """
            <h1>Login Successful</h1>
            <p>Welcome to the application.</p>
            <a href="/">Logout</a>
            """

        else:

            write_log(
                "LOGIN_FAILED",
                username,
                "FAILED"
            )

            return """
            <h1>Login Failed</h1>
            <p>Invalid username or password.</p>
            <a href="/">Try Again</a>
            """

    write_log(
        "LOGIN_PAGE",
        "",
        "INFO"
    )

    return render_template_string(LOGIN_PAGE)


@app.route("/admin")
def admin():

    write_log(
        "ADMIN_ACCESS",
        "",
        "INFO"
    )

    return """
    <h1>Admin Panel</h1>
    <p>This is a protected admin page.</p>
    """


@app.route("/test-suspicious")
def suspicious():

    write_log(
        "SUSPICIOUS_REQUEST",
        "",
        "WARNING"
    )

    return """
    <h1>Suspicious Request Logged</h1>
    """


@app.route("/404-test")
def error_test():

    write_log(
        "404_ERROR",
        "",
        "WARNING"
    )

    return """
    <h1>404 Test Event</h1>
    """


if __name__ == "__main__":

    print("Security monitoring application started.")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )