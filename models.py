from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Students(db.Model):
	__tablename__ = "students"

	student_id = db.Column(db.Integer, primary_key=True)
	full_name = db.Column(db.String(55))
	email= db.Column(db.String(55))
	year= db.Column(db.String(55))
	password = db.Column(db.String(55))
	gender = db.Column(db.String(55))
	hobbies = db.Column(db.String(80))
	country = db.Column(db.String(55))

	def __init__(self, full_name, email, year,password, gender, hobbies, country):
		self.full_name = full_name
		self.email = email
		self.year = year
		self.password = password
		self.gender = gender
		self.hobbies = hobbies
		self.country = country

	def __repr__(self):
		return f'{self.full_name}'





