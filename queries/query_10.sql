SELECT DISTINCT subjects.id, subjects.name
FROM subjects
JOIN grades ON subjects.id = grades.subject_id
JOIN teachers ON subjects.teacher_id = teachers.id
WHERE grades.student_id = 1
AND teachers.id = 1
ORDER BY subjects.name;