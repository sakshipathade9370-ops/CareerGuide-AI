from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")



@app.route("/student")
def student():
    return render_template("student.html")

@app.route("/career-fields")
def career_fields():
    return render_template("career-fields.html")

@app.route("/college")
def college():
    return render_template("college.html")

@app.route("/entrance-exam")
def entrance_exam():
    return render_template("entrance_exam.html")

@app.route("/recommendation")
def recommendation():
    return render_template("recommendations.html")

@app.route("/job")
def job():
    return render_template("job.html")

@app.route("/scholarship")
def scholarship():
    return render_template("scholarship.html")

@app.route("/interview")
def interview():
    return render_template("interview.html")


if __name__ == "__main__":
    app.run(debug=True)