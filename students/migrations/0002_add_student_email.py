from django.db import migrations


def add_student_email_rara(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    students_rara = [
        ('Renz', 20, 'BSIT', 'Renz@gmail.com'),
        ('Dave', 22, 'BSIT', 'Dave@gmail.com'),
        ('Emman', 21, 'BSIT', 'Emman@gmail.com'),
        ('Josh', 23, 'BSIT', 'Josh@gmail.com'),
        ('Kirby', 21, 'BSIT', 'Kirby@gmail.com'),
        ('Nicko', 21, 'BSHM', 'Nicko@gmail.com'),
        ('Tyron', 21, 'BSHM', 'Tyron@gmail.com'),
        ('Pal', 20, 'BSHM', 'Pal@gmail.com'),
        ('King', 23, 'BSHM', 'King@gmail.com'),
        ('Pao', 20, 'BSHM', 'Pao@gmail.com'),
    ]

    for name, age, course, email in students_rara:
        Student.objects.get_or_create(
            email=email,
            defaults={
                'name': name,
                'age': age,
                'course': course,
            },
        )


def remove_student_email_rara(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    emails_rara = [
        'Renz@gmail.com',
        'Dave@gmail.com',
        'Emman@gmail.com',
        'Josh@gmail.com',
        'Kirby@gmail.com',
        'Nicko@gmail.com',
        'Tyron@gmail.com',
        'Pal@gmail.com',
        'King@gmail.com',
        'Pao@gmail.com',
    ]
    Student.objects.filter(email__in=emails_rara).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('students', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_student_email_rara, remove_student_email_rara),
    ]
