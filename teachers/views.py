from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher


def teacher_create(request):
    if request.method == 'POST':
        form_rara = TeacherForm(request.POST)
        if form_rara.is_valid():
            form_rara.save()
            return redirect('teacher_list')
    else:
        form_rara = TeacherForm()
    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form_rara': form_rara,
            'title_rara': 'Add Teacher',
        },
    )


def teacher_list(request):
    teachers_rara = Teacher.objects.all().order_by('id')
    return render(
        request,
        'teachers/teacher_list.html',
        {'teachers_rara': teachers_rara},
    )


def teacher_update(request, pk):
    teacher_rara = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form_rara = TeacherForm(request.POST, instance=teacher_rara)
        if form_rara.is_valid():
            form_rara.save()
            return redirect('teacher_list')
    else:
        form_rara = TeacherForm(instance=teacher_rara)
    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form_rara': form_rara,
            'title_rara': 'Update Teacher',
        },
    )


def teacher_delete(request, pk):
    teacher_rara = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher_rara.delete()
        return redirect('teacher_list')
    return render(
        request,
        'teachers/teacher_confirm_delete.html',
        {'teacher_rara': teacher_rara},
    )
