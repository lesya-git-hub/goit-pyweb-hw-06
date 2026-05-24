SELECT students.fullname, grades.grade, grades.date_of
FROM grades
JOIN students ON grades.student_id = students.id
WHERE students.group_id = 1
AND grades.subject_id = 1
AND grades.date_of = (
    SELECT MAX(grades.date_of)
    FROM grades
    JOIN students ON grades.student_id = students.id
    WHERE students.group_id = 1
    AND grades.subject_id = 1
)
ORDER BY students.fullname;