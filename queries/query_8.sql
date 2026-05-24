SELECT teachers.fullname, ROUND(AVG(grades.grade), 2) AS average_grade
FROM teachers
JOIN subjects ON teachers.id = subjects.teacher_id
JOIN grades ON subjects.id = grades.subject_id
WHERE teachers.id = 1
GROUP BY teachers.id;