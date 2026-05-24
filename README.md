# Student Database Management System

This project is a Python-based student database management system built with SQLAlchemy and SQLite.

The application creates and fills a relational database with randomly generated data using the Faker package.
It also contains a collection of SQL queries for retrieving analytical information from the database.

## Technologies Used

* Python
* SQLite
* SQLAlchemy
* Faker

## Project Structure

```text
├── models.py
├── seed.py
├── main.py
├── requirements.txt
├── students.db
│
└── queries/
    ├── query_1.sql
    ├── query_2.sql
    ├── ...
    └── query_12.sql
```

## Database Structure

The database contains the following tables:

* Groups
* Students
* Teachers
* Subjects
* Grades

Relationships between tables are implemented using SQLAlchemy ORM.

## Features

* Creates SQLite database automatically
* Generates fake data using Faker
* Supports relationships between entities
* Executes analytical SQL queries
* Demonstrates ORM and raw SQL usage together

## Installation

Clone the repository:

```bash
git clone <your_repository_link>
cd <repository_name>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Create and Fill Database

Run:

```bash
python seed.py
```

This command:

* creates the database,
* creates all tables,
* fills them with random fake data.

## Run SQL Queries

Execute queries using:

```bash
python main.py
```

The project contains separate SQL files for each query inside the `queries` folder.

## Example Queries

* Top 5 students by average grade
* Average grade by group
* Courses taught by a teacher
* Student grades by subject
* Average grades given by teachers
* Courses attended by students

## Author

Lesya Sakhnovska
