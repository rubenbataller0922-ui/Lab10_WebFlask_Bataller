from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users' # optional but good practice
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)
    
    def __repr__(self):
        return f'<User {self.email}>'
    
class Student(db.Model):
    __tablename__ = 'students' # optional but good practice
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    
    def __repr__(self):
        return f'<Student {self.full_name}>'

# ================= TRY IT =================

if __name__ == "__main__":
    from app import app

    with app.app_context():

        # Create tables if they don't exist
        db.create_all()

        # Add a sample student
        sample_student = Student(
            full_name="Maria Santos",
            email="maria@example.com"
        )

        # Prevent duplicate entries
        existing_student = Student.query.filter_by(
            email="maria@example.com"
        ).first()

        if not existing_student:
            db.session.add(sample_student)
            db.session.commit()
            print("Sample student added successfully!")
        else:
            print("Sample student already exists.")

        # Display all students
        print("\nStudent List:")
        all_students = Student.query.all()

        for s in all_students:
            print(f"{s.id}: {s.full_name} ({s.email})")