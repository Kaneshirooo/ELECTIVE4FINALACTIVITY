from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def home(request):
    return HttpResponse("Welcome to the Home Page!")


def about(request):
    return HttpResponse("This is the About Page.")


def student_create(request):
    if request.method == 'POST':
        form_rara = StudentForm(request.POST)
        if form_rara.is_valid():
            form_rara.save()
            return redirect('student_list')
    else:
        form_rara = StudentForm()
    return render(
        request,
        'students/student_form.html',
        {
            'form_rara': form_rara,
            'title_rara': 'Add Student',
        },
    )


def student_list(request):
    students_rara = Student.objects.all().order_by('id')
    return render(
        request,
        'students/student_list.html',
        {'students_rara': students_rara},
    )


def student_update(request, pk):
    student_rara = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form_rara = StudentForm(request.POST, instance=student_rara)
        if form_rara.is_valid():
            form_rara.save()
            return redirect('student_list')
    else:
        form_rara = StudentForm(instance=student_rara)

    return render(
        request,
        'students/student_form.html',
        {
            'form_rara': form_rara,
            'title_rara': 'Update Student',
        },
    )


def student_delete(request, pk):
    student_rara = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student_rara.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student_rara': student_rara},
    )
