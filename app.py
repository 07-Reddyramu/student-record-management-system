from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Fixed roll number part
college_code = "24KH5A04"

# Student names (edit names here)
students = {
    "01": "A.Mahesh",
    "03": "A.Shiva",
    "12": "K.Siva Reddy",
    "14": "K.Obu",
    "16": "K.Gnansewar",
    "21": "N.MAhesh",
    "22": "N.Bala Siva",
    "23": "P.Bharath",
    "24": "P.Deva",
    "25": "P.Vishnu",
    "26": "P.Bharath",
    "28": "P.Sai",
    "29": "S.Balaji",
    "30": "S.Irfan",
    "34": "V.Ramu",
    "35": "V.Moulali",
    "36": "Y.Dinesh",
    "18": "None"
}

# Store marks so they don't change during program running
student_marks = {}


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        last_two = request.form["roll"]

        if last_two in students:

            roll_no = college_code + last_two

            # Generate marks only once
            if last_two not in student_marks:
                student_marks[last_two] = [
                    random.randint(35, 100)
                    for i in range(5)
                ]

            marks = student_marks[last_two]

            total = sum(marks)
            percentage = total / 5

            if percentage >= 90:
                grade = "A+"
            elif percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 60:
                grade = "C"
            elif percentage >= 50:
                grade = "D"
            else:
                grade = "Fail"

            result = {
                "roll": roll_no,
                "name": students[last_two],
                "marks": marks,
                "total": total,
                "percentage": round(percentage, 2),
                "grade": grade
            }

        else:
            result = {
                "error": "Invalid Roll Number"
            }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)