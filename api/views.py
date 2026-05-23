from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import mixins
from rest_framework.generics import GenericAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet
from .models import Employee
from .serializers import EmployeeSerializer 
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
# from .pagination import MyPagination
# from .pagination import MyLimitOffsetPagination



# Create your views here.

# implement the following endpoints using class-based views from this 4 diffrent techinques uisng APIView, GenericAPIView, mixins, and ViewSet:

# 1. GET /api/employees/ - List all employees
# 2. POST /api/employees/ - Create a new employee
# 3. GET /api/employees/<id>/ - Retrieve a specific employee by ID
# 4. PUT /api/employees/<id>/ - Update a specific employee by ID
# 5. DELETE /api/employees/<id>/ - Delete a specific employee by ID


# 1) USING APIView
# class EmployeeAPIView(APIView):
#     def get(self, request):

#         emp_id = request.query_params.get('emp_id')
        

        

#         employees = Employee.objects.all()

#         paginator = MyLimitOffsetPagination()

#         paginated_employees = paginator.paginate_queryset(
#             employees,
#             request
#         )
#         if emp_id:
#             employees = employees.filter(emp_id=emp_id)
#         serializer = EmployeeSerializer(employees, many=True)
        
#         serializer = EmployeeSerializer(paginated_employees, many=True)
#         return paginator.get_paginated_response(serializer.data)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

# class EmployeeDetailAPIView(APIView):
#     def get_object(self, id):
#         try:
#             return Employee.objects.get(id=id)
#         except Employee.DoesNotExist:
#             return None

#     def get(self, request, id):
#         employee = self.get_object(id)
#         if employee is None:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         serializer = EmployeeSerializer(employee)
#         return Response(serializer.data)

#     def put(self, request, id):
#         employee = self.get_object(id)
#         if employee is None:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         serializer = EmployeeSerializer(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, id):
#         employee = self.get_object(id)
#         if employee is None:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)





# 2) USING GenericAPIView and mixins
# class EmployeeAPIView(mixins.ListModelMixin, mixins.CreateModelMixin, GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
#     # pagination_class = MyPagination
#     pagination_class = MyLimitOffsetPagination

#     def get(self, request):
#         return self.list(request)

#     def post(self, request):
#         return self.create(request)
    


# class EmployeeDetailAPIView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
#     lookup_field = 'id'

#     def get(self, request, id):
#         return self.retrieve(request, id=id)

#     def put(self, request, id):
#         return self.update(request, id=id)

#     def delete(self, request, id):
#         return self.destroy(request, id=id)
    


# 3) USING GenericAPIView
class EmployeeAPIView(ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    # filter_backends = [DjangoFilterBackend]
    # filterset_fields = ['emp_id', 'name', 'email', 'designation', 'department']

    filter_backends = [SearchFilter]
    search_fields = ['emp_id', 'name', 'email', 'designation', 'department']
    # pagination_class = MyPagination
    # pagination_class = MyLimitOffsetPagination





class EmployeeDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = 'id'





# 4) USING ViewSet
# class EmployeeViewSet(ModelViewSet):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
#     pagination_class = MyPagination





