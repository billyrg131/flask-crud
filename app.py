from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Students

app = Flask(__name__)
app.secret_key = "jashdjahi7326726"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///students.sqlite3"
db.init_app(app)


@app.route("/")
def index():
    students = Students.query.all()
    return render_template("index.html", students=students)


@app.before_first_request
def create_table():
    db.create_all()


@app.route('/create', methods=["GET", "POST"])
def create():
    if request.method == 'GET':
        return render_template('create.html')

    if request.method == 'POST':
        hobby = request.form.getlist('hobbies')
        hobbies = ",".join(map(str, hobby))
        full_name = request.form["full_name"]
        email = request.form["email"]
        year = request.form["year"]
        password = request.form["password"]
        gender = request.form["gender"]
        hobbies = hobbies
        country = request.form["country"]

        students = Students(
            full_name=full_name,
            email=email,
            year=year,
            password=password,
            gender=gender,
            hobbies=hobbies,
            country=country
        )

        db.session.add(students)
        db.session.commit()
    return render_template('create.html')


@app.route("/<int:id>/edit", methods=["GET", "POST"])
def edit(id):
    students = Students.query.filter_by(student_id=id).first()
    if request.method == "POST":
        db.session.delete(students)
        db.session.commit()
        if students:
            full_name = request.form["full_name"]
            hobby = request.form.getlist("hobbies")
            hobbies = ",".join(map(str, hobby))
            email = request.form["email"]
            year = request.form["year"]
            password = request.form["password"]
            gender = request.form["gender"]
            hobbies = hobbies
            country = request.form["country"]
                

            students = Students(
                full_name=full_name,
                email=email,
                year=year,
                password=password,
                gender=gender,
                hobbies=hobbies,
                country=country
            ) 
            db.session.add(students)
            db.session.commit()
            flash(f"Update Student Info")

    return render_template('edit.html', student=students)


@app.route("/<int:id>/delete", methods=["GET", "POST"])
def delete(id):
    students = Students.query.filter_by(student_id=id).first()
    if request.method == 'POST':
        if students:
            db.session.delete(students)
            db.session.commit()
            flash("Deleted student")
            return redirect("/")
        
    return render_template("delete.html")


if __name__ == '__main__':
    app.run(debug=True)
