from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

def student_create_view(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'idcards/student_form.html', {'form': form})

def student_list_view(request):
    students = Student.objects.all()
    return render(request, 'idcards/student_list.html', {'students': students})
