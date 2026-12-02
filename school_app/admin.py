from django.contrib import admin
from .models import Subject, SchoolClass, Student, Teacher, Schedule
# Register your models here.
admin.site.register(Subject)
admin.site.register(SchoolClass)
admin.site.register(Student)
admin.site.register(Teacher)
