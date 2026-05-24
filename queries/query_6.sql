SELECT students.id, students.fullname
FROM students
WHERE students.group_id = 1
ORDER BY students.fullname;