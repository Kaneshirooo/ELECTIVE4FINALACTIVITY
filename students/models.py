from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField(
        default="example@email.com",
        unique=True,
    )
    year_level = models.IntegerField(
        default=1,
    )
    student_id = models.CharField(
        default="22-SN-0000",
        max_length=20,
        unique=True,
    )

    def __str__(self):
        return f"{self.student_id} - {self.name}"
