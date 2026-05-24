from random import randint, choice, sample
from datetime import date, timedelta
from faker import Faker

from models import Base, engine, Session, Group, Student, Teacher, Subject, Grade

fake = Faker()

SUBJECTS = [
    "Mathematics",
    "Physics",
    "History",
    "Computer Science",
    "English",
    "Biology",
    "Economics",
    "Philosophy",
]


def random_date():
    start_date = date(2025, 9, 1)
    end_date = date(2026, 5, 20)
    delta_days = (end_date - start_date).days
    return start_date + timedelta(days=randint(0, delta_days))


def seed_database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    session = Session()

    groups = [Group(name=f"Group {i}") for i in range(1, 4)]
    session.add_all(groups)

    teachers = [Teacher(fullname=fake.name()) for _ in range(5)]
    session.add_all(teachers)
    session.flush()

    subjects = [
        Subject(name=name, teacher=choice(teachers))
        for name in sample(SUBJECTS, randint(5, 8))
    ]
    session.add_all(subjects)
    session.flush()

    students = [
        Student(fullname=fake.name(), group=choice(groups))
        for _ in range(randint(30, 50))
    ]
    session.add_all(students)
    session.flush()

    for student in students:
        for _ in range(randint(10, 20)):
            grade = Grade(
                student=student,
                subject=choice(subjects),
                grade=randint(60, 100),
                date_of=random_date(),
            )
            session.add(grade)

    session.commit()
    session.close()

    print("Database was created and filled with fake data.")


if __name__ == "__main__":
    seed_database()