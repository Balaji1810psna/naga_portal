from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "nagaerp"

# =====================================
# APPLICATION DETAILS
# =====================================

applications = {

    "oyalo": {
        "name": "OYALO APPLICATION",
        "admin": "Balaji ",
        "username": "oylao_admin",
        "password": "oylao123"
    },

    "hrms": {
        "name": "HRMS APPLICATION",
        "admin": "Karthick",
        "username": "hrms_admin",
        "password": "hrms123"
    },

    "crm": {
        "name": "CRM APPLICATION",
        "admin": "Jeeva ",
        "username": "crm_admin",
        "password": "crm123"
    },

    "erp": {
        "name": "ERP APPLICATION",
        "admin": "Kumar",
        "username": "erp_admin",
        "password": "erp123"
    },

    "analytics": {
        "name": "ANALYTICS APPLICATION",
        "admin": "Ram ",
        "username": "analytics_admin",
        "password": "analytics123"
    },

    "support": {
        "name": "SUPPORT APPLICATION",
        "admin": "Karan",
        "username": "support_admin",
        "password": "support123"
    }

}

# =====================================
# USERS FOR EACH APP
# =====================================

users = {

    "oyalo": [
        {"username": "Arun", "password": "arun123"},
        {"username": "Raj", "password": "raj123"}
    ],

    "hrms": [
        {"username": "Karthik", "password": "hrms123"}
    ],

    "crm": [
        {"username": "Vignesh", "password": "crm123"}
    ],

    "erp": [
        {"username": "Kumar", "password": "erp123"}
    ],

    "analytics": [
        {"username": "Ram", "password": "analytics123"}
    ],

    "support": [
        {"username": "Karan", "password": "support123"}
    ]
}

# =====================================
# LOGIN PAGE
# =====================================

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "P.T.BALAJI" and password == "Balaji@2005":

            session["user"] = username

            return redirect("/dashboard")

        else:

            return render_template(
                "login.html",
                error="Invalid Username or Password"
            )

    return render_template("login.html")


# =====================================
# DASHBOARD
# =====================================

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("dashboard.html")


# =====================================
# LOGOUT
# =====================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# =====================================
# OPEN APPLICATION PAGE
# =====================================

@app.route("/app/<app_name>")
def app_page(app_name):

    if "user" not in session:
        return redirect("/")

    if app_name not in applications:
        return "Application Not Found"

    return render_template(
        "application.html",
        app_data=applications[app_name],
        app_name=app_name,
        user_list=users[app_name]
    )


# =====================================
# ADD USER
# =====================================

@app.route("/add_user/<app_name>", methods=["POST"])
def add_user(app_name):

    username = request.form["username"]
    password = request.form["password"]

    users[app_name].append({
        "username": username,
        "password": password
    })

    return redirect(f"/app/{app_name}")


# =====================================
# DELETE USER
# =====================================

@app.route("/delete_user/<app_name>/<username>")
def delete_user(app_name, username):

    if app_name in users:

        users[app_name] = [

            user

            for user in users[app_name]

            if user["username"] != username

        ]

    return redirect(f"/app/{app_name}")


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)