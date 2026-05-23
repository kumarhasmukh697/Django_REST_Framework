from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'



    # Add validation to ensure
    # Emai domain must be from the company (e.g., @company.com)
    # Salary must be a positive number
    # emp_id must follow the format "EMP" followed by numbers
    def validate_email(self, value):
        if not value.endswith('@company.com'):
            raise serializers.ValidationError("Email must be from the company domain (@company.com).")
        return value

    def validate_salary(self, value):
        if value <= 0:
            raise serializers.ValidationError("Salary must be a positive number.")
        return value

    def validate_emp_id(self, value):
        if not value.startswith('EMP') or not value[3:].isdigit():
            raise serializers.ValidationError("emp_id must follow the format 'EMP' followed by numbers.")
        return value