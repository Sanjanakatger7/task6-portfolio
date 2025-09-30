from flask import Flask, render_template, request, redirect, url_for, flash
import csv
import os

app = Flask(__name__)
# IMPORTANT: change this to a random secret in production (do not share)
app.config['SECRET_KEY'] = 'thisisrandomsecretstring'

DATA_FILE = 'submissions.csv'  # where contact messages will be saved

@app.route("/")
def index():
    # Replace the profile, skills, and projects with your real content
    profile = {
        "name": "Sanjana",
        "title": "Aspiring Python Developer",
        "bio": "Short bio — who you are, what you do, and what you like to build."
    }
    skills = ["Python", "Flask", "HTML/CSS", "Pandas", "SQL"]
    projects = [
        {"title": "Project One", "description": "Short description of Project One", "link": "#"},
        {"title": "Project Two", "description": "Short description of Project Two", "link": "#"}
    ]
    return render_template("index.html", profile=profile, skills=skills, projects=projects)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please fill all fields in the contact form.", "error")
        return redirect(url_for("index") + "#contact")

    # Ensure directory exists (it will — file lives in project folder)
    try:
        file_exists = os.path.isfile(DATA_FILE)
        with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["name", "email", "message"])
            writer.writerow([name, email, message])
    except Exception as e:
        flash("Failed to save your message. Error: " + str(e), "error")
        return redirect(url_for("index") + "#contact")

    flash("Thank you! Your message was received.", "success")
    return redirect(url_for("index") + "#contact")

if __name__ == "__main__":
    # debug=True helpful while developing; change to False for production
    app.run(debug=True, host="0.0.0.0", port=5000)
 