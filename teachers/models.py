from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    subject = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    teacher_id = models.CharField(
        default='22-TN-0000',
        max_length=20,
        unique=True,
    )

    def __str__(self):
        return f"{self.teacher_id} - {self.name}"
