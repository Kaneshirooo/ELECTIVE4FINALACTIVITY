from django.db import migrations, models


def populate_student_ids_rara(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    for student_rara in Student.objects.order_by('id'):
        student_rara.student_id = f"22-SN-{student_rara.id:04d}"
        student_rara.save(update_fields=['student_id'])


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0002_add_student_email'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='student_id',
            field=models.CharField(default='22-SN-0000', max_length=20),
        ),
        migrations.AddField(
            model_name='student',
            name='year_level',
            field=models.IntegerField(default=1),
        ),
        migrations.AlterField(
            model_name='student',
            name='email',
            field=models.EmailField(default='example@email.com', max_length=254, unique=True),
        ),
        migrations.RunPython(populate_student_ids_rara, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='student',
            name='student_id',
            field=models.CharField(default='22-SN-0000', max_length=20, unique=True),
        ),
    ]
