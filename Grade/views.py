from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Avg, Count
from .models import Student, Subject, Grade
from .forms import StudentForm, SubjectForm, GradeForm

def dashboard(request):
    total_students = Student.objects.count()
    total_subjects = Subject.objects.count()
    total_grades = Grade.objects.count()
    
    recent_grades = Grade.objects.select_related('student', 'subject')[:5]
    
    top_students = Student.objects.annotate(
        avg_score=Avg('grade__score'),
        grade_count=Count('grade')
    ).filter(grade_count__gt=0).order_by('-avg_score')[:5]
    
    context = {
        'total_students': total_students,
        'total_subjects': total_subjects,
        'total_grades': total_grades,
        'recent_grades': recent_grades,
        'top_students': top_students,
    }
    return render(request, 'grades/dashboard.html', context)

def student_list(request):
    students = Student.objects.all()
    return render(request, 'grades/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'grades/add_student.html', {'form': form})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    grades = Grade.objects.filter(student=student).select_related('subject')
    context = {
        'student': student,
        'grades': grades,
        'average_score': student.get_average_score()
    }
    return render(request, 'grades/student_detail.html', context)

def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, 'grades/subject_list.html', {'subjects': subjects})

def add_subject(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject added successfully!')
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'grades/add_subject.html', {'form': form})

def grade_list(request):
    grades = Grade.objects.select_related('student', 'subject').all()
    return render(request, 'grades/grade_list.html', {'grades': grades})

def add_grade(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Grade added successfully!')
                return redirect('grade_list')
            except Exception as e:
                messages.error(request, 'Grade already exists for this student and subject!')
    else:
        form = GradeForm()
    return render(request, 'grades/add_grade.html', {'form': form})

def edit_grade(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grade updated successfully!')
            return redirect('grade_list')
    else:
        form = GradeForm(instance=grade)
    return render(request, 'grades/edit_grade.html', {'form': form, 'grade': grade})

def delete_grade(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == 'POST':
        grade.delete()
        messages.success(request, 'Grade deleted successfully!')
        return redirect('grade_list')
    return render(request, 'grades/delete_grade.html', {'grade': grade})
