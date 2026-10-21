from datetime import date
from app import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # "admin" or "trainer"
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)


class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    duration_months = db.Column(db.Integer, nullable=False)
    total_fee = db.Column(db.Numeric(10, 2), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)


class Intake(db.Model):
    __tablename__ = "intakes"

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    course = db.relationship("Course", backref="intakes")


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    student_number = db.Column(db.String(20), unique=True, nullable=False)

    # personal
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    national_id = db.Column(db.String(20), unique=True, nullable=False)

    # contact
    phone = db.Column(db.String(20), nullable=False)
    alt_phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.String(255))

    # guardian
    guardian_name = db.Column(db.String(100))
    guardian_relationship = db.Column(db.String(50))
    guardian_phone = db.Column(db.String(20))

    # academic
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)
    intake_id = db.Column(db.Integer, db.ForeignKey("intakes.id"), nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    registration_date = db.Column(db.Date, default=date.today, nullable=False)
    expected_completion_date = db.Column(db.Date)
    status = db.Column(db.String(20), default="active", nullable=False)

    # file paths (the files live in uploads/)
    passport_photo = db.Column(db.String(255))
    id_front = db.Column(db.String(255))
    id_back = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    course = db.relationship("Course", backref="students")
    intake = db.relationship("Intake", backref="students")
    trainer = db.relationship("User", backref="assigned_students")