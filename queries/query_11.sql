SELECT students.fullname AS student,
       teachers.fullname AS teacher,
       ROUND(AVG(grades.grade), 2) AS average_grade
FROM grades
JOIN students ON grades.student_id = students.id
JOIN subjects ON grades.subject_id = subjects.id
JOIN teachers ON subjects.teacher_id = teachers.id
WHERE students.id = 1
AND teachers.id = 1
GROUP BY students.id, teachers.id;