
📌 Project Overview:
A backend for students to submit assignments and teachers to view and comment on them.

🧩 API Endpoints:
✅ POST /students/
Register student


✅ POST /teachers/
Register teacher
✅ POST /assignments/
Submit assignment
 Form fields:
student_name (Form)


subject (Form)


description (Form)


file (File)


✅ GET /assignments/
List all submitted assignments
✅ GET /students/{name}/assignments/
View assignments from a specific student
✅ POST /assignments/{assignment_id}/comment
Teacher adds a comment
 Form fields:
teacher_name (Form)


comment (Form)



🧱 Data Models:



👥 Suggested Team Roles:
Student/teacher registration


Assignment submission with file handling


Assignment listing & filter


Commenting system
