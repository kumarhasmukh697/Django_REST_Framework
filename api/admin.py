from django.contrib import admin
from .models import Employee

# Register your models here.

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('emp_id', 'name', 'email', 'designation', 'department', 'salary', 'date_joined', 'is_active')
    search_fields = ('emp_id', 'name', 'email', 'designation', 'department')
    list_filter = ('department', 'designation', 'is_active')
