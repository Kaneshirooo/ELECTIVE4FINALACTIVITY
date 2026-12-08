import os
import sys
import django

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_information_system.settings')
django.setup()

from students.models import Student

students_rara = [
    {'student_id': '22-SN-0001', 'name': 'Renz', 'age': 20, 'course': 'BSIT', 'year_level': 1, 'email': 'Renz@gmail.com'},
    {'student_id': '22-SN-0002', 'name': 'Dave', 'age': 22, 'course': 'BSIT', 'year_level': 1, 'email': 'Dave@gmail.com'},
    {'student_id': '22-SN-0003', 'name': 'Emman', 'age': 21, 'course': 'BSIT', 'year_level': 1, 'email': 'Emman@gmail.com'},
    {'student_id': '22-SN-0004', 'name': 'Josh', 'age': 23, 'course': 'BSIT', 'year_level': 1, 'email': 'Josh@gmail.com'},
    {'student_id': '22-SN-0005', 'name': 'Kirby', 'age': 21, 'course': 'BSIT', 'year_level': 1, 'email': 'Kirby@gmail.com'},
    {'student_id': '22-SN-0006', 'name': 'Nicko', 'age': 21, 'course': 'BSHM', 'year_level': 1, 'email': 'Nicko@gmail.com'},
    {'student_id': '22-SN-0007', 'name': 'Tyron', 'age': 21, 'course': 'BSHM', 'year_level': 1, 'email': 'Tyron@gmail.com'},
    {'student_id': '22-SN-0008', 'name': 'Pal', 'age': 20, 'course': 'BSHM', 'year_level': 1, 'email': 'Pal@gmail.com'},
    {'student_id': '22-SN-0009', 'name': 'King', 'age': 23, 'course': 'BSHM', 'year_level': 1, 'email': 'King@gmail.com'},
    {'student_id': '22-SN-0010', 'name': 'Pao', 'age': 20, 'course': 'BSHM', 'year_level': 1, 'email': 'Pao@gmail.com'},
]

for s_rara in students_rara:
    obj, created = Student.objects.update_or_create(
        email=s_rara['email'],
        defaults={
            'student_id': s_rara['student_id'],
            'name': s_rara['name'],
            'age': s_rara['age'],
            'course': s_rara['course'],
            'year_level': s_rara['year_level'],
        },
    )
    status = "Created" if created else "Updated"
    print(f"[{status}] {obj.student_id}: {obj.name} - {obj.course}")

print(f"\nTotal students in database: {Student.objects.count()}")
