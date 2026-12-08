import os
import sys
import django

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_information_system.settings')
django.setup()

from django.core.management import call_command
from django.db import connection
from students.models import Student
from teachers.models import Teacher

# If 0002_add_initial_students was applied previously, update record to 0002_add_student_email
try:
    with connection.cursor() as cursor:
        cursor.execute(
            "UPDATE django_migrations SET name='0002_add_student_email' "
            "WHERE app='students' AND name='0002_add_initial_students';"
        )
except Exception:
    pass

print("Applying migrations...")
call_command('migrate')

print("\nVerifying students in database:")
students_rara = Student.objects.all().order_by('id')
for s_rara in students_rara:
    print(
        f"ID #{s_rara.id} ({s_rara.student_id}): {s_rara.name:<8} | "
        f"Age: {s_rara.age} | Course: {s_rara.course} | "
        f"Year: {s_rara.year_level} | Email: {s_rara.email}"
    )

teachers_rara = Teacher.objects.all().order_by('id')
print(f"\n[SUCCESS] Total {students_rara.count()} students and {teachers_rara.count()} teachers ready!")
