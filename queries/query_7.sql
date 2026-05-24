SELECT students.fullname, grades.grade, grades.date_of
FROM students
JOIN grades ON students.id = grades.student_id
WHERE students.group_id = 1
AND grades.subject_id = 1
ORDER BY students.fullname, grades.date_of;