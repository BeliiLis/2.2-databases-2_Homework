from django.shortcuts import render
from .models import Student

def student_list(request):
    students = Student.objects.all().prefetch_related('teachers')
    return render(request, 'school/student_list.html', {'students': students})