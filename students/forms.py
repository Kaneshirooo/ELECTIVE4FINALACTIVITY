from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'name',
            'age',
            'course',
            'email',
            'year_level',
            'student_id',
        ]

    def clean_year_level(self):
        year_level_rara = self.cleaned_data['year_level']

        if year_level_rara < 1 or year_level_rara > 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )

        return year_level_rara
