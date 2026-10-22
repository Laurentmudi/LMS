from datetime import date
from app import db


# this for users

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) 
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)


# this for courses

class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    duration_months = db.Column(db.Integer, nullable=False)
    total_fee = db.Column(db.Numeric(10, 2), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)


class CourseModule(db.Model):
    __tablename__ = "course_modules"

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    position = db.Column(db.Integer, nullable=False)  

    course = db.relationship("Course", backref="modules")


class Intake(db.Model):
    __tablename__ = "intakes"

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey("users.id")) 
    name = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    course = db.relationship("Course", backref="intakes")
    trainer = db.relationship("User", backref="assigned_intakes")


# this is for students

class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    student_number = db.Column(db.String(20), unique=True, nullable=False)

    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    national_id = db.Column(db.String(20), unique=True, nullable=False)

    phone = db.Column(db.String(20), nullable=False)
    alt_phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.String(255))

    guardian_name = db.Column(db.String(100))
    guardian_relationship = db.Column(db.String(50))
    guardian_phone = db.Column(db.String(20))

    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)
    intake_id = db.Column(db.Integer, db.ForeignKey("intakes.id"), nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    registration_date = db.Column(db.Date, default=date.today, nullable=False)
    expected_completion_date = db.Column(db.Date)
    status = db.Column(db.String(20), default="active", nullable=False)

    passport_photo = db.Column(db.String(255))
    id_front = db.Column(db.String(255))
    id_back = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    course = db.relationship("Course", backref="students")
    intake = db.relationship("Intake", backref="students")
    trainer = db.relationship("User", backref="assigned_students")


# this for fee and other transactions

class Installment(db.Model):
    __tablename__ = "installments"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    installment_no = db.Column(db.Integer, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    amount_due = db.Column(db.Numeric(10, 2), nullable=False)

    student = db.relationship("Student", backref="installments")


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)
    receipt_number = db.Column(db.String(30), unique=True, nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    payment_date = db.Column(db.Date, default=date.today, nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.String(20), nullable=False)  # "cash", "mpesa", "bank"
    mpesa_code = db.Column(db.String(20), unique=True)
    recorded_by_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    student = db.relationship("Student", backref="payments")
    recorded_by = db.relationship("User", backref="payments_recorded")


# this for student attendance

class Attendance(db.Model):
    __tablename__ = "attendance"
    __table_args__ = (
        db.UniqueConstraint("student_id", "attendance_date", name="uq_attendance_student_date"),
    )

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    attendance_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(10), nullable=False)  # "present", "absent", "late"
    recorded_by_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    student = db.relationship("Student", backref="attendance_records")
    recorded_by = db.relationship("User", backref="attendance_recorded")


# progress and remarks 
class StudentProgress(db.Model):
    __tablename__ = "student_progress"
    __table_args__ = (
        db.UniqueConstraint("student_id", "module_id", name="uq_progress_student_module"),
    )

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    module_id = db.Column(db.Integer, db.ForeignKey("course_modules.id"), nullable=False)
    completed_at = db.Column(db.Date, default=date.today, nullable=False)
    completed_by_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    student = db.relationship("Student", backref="progress_records")
    module = db.relationship("CourseModule", backref="progress_records")
    completed_by = db.relationship("User", backref="progress_marked")


class StudentRemark(db.Model):
    __tablename__ = "student_remarks"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    remark = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    student = db.relationship("Student", backref="remarks")
    trainer = db.relationship("User", backref="remarks_written")


# certs
class Certificate(db.Model):
    __tablename__ = "certificates"

    id = db.Column(db.Integer, primary_key=True)
    certificate_number = db.Column(db.String(30), unique=True, nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), unique=True, nullable=False)
    completion_date = db.Column(db.Date, nullable=False)
    issue_date = db.Column(db.Date, default=date.today, nullable=False)
    issued_by_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    student = db.relationship("Student", backref=db.backref("certificate", uselist=False))
    issued_by = db.relationship("User", backref="certificates_issued")


# notifications, logs, settings
class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"))
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))        
    channel = db.Column(db.String(20), nullable=False)  
    notification_type = db.Column(db.String(40), nullable=False) 
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default="pending", nullable=False)  
    is_read = db.Column(db.Boolean, default=False, nullable=False)
    sent_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    student = db.relationship("Student", backref="notifications")
    user = db.relationship("User", backref="notifications")


class ActivityLog(db.Model):
    __tablename__ = "activity_logs"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    action = db.Column(db.String(50), nullable=False) 
    entity = db.Column(db.String(50))               
    entity_id = db.Column(db.Integer)
    details = db.Column(db.Text)
    ip_address = db.Column(db.String(45))
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)

    user = db.relationship("User", backref="activity_logs")


class SystemSetting(db.Model):
    __tablename__ = "system_settings"

    id = db.Column(db.Integer, primary_key=True)
    setting_key = db.Column(db.String(50), unique=True, nullable=False)
    setting_value = db.Column(db.Text)