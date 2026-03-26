from flask import Flask, render_template, request, redirect, session
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"   # you can change this

# login credentials
USERNAME = "Aiman123"
PASSWORD = "aiman2006"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect("/gallery")
        else:
            return "Wrong credentials 😢"

    return render_template("login.html")


@app.route("/gallery")
def gallery():
    if "user" in session:
        return render_template("gallery.html")
    return redirect("/")


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# ✅ IMPORTANT FOR RENDER
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Render gives PORT
    app.run(host="0.0.0.0", port=port)