from django.contrib import admin
from .models import Student, Subject, Grade

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_name', 'get_average_score', 'created_at')
    list_filter = ('class_name', 'created_at')
    search_fields = ('name', 'class_name')
    ordering = ('class_name', 'name')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'score', 'created_at')
    list_filter = ('subject', 'student__class_name', 'created_at')
    search_fields = ('student__name', 'subject__name')
    ordering = ('-created_at',)

