from django.urls import include, path
from .views import EmployeeAPIView, EmployeeDetailAPIView
from rest_framework.routers import DefaultRouter
# from .views import EmployeeViewSet

# router = DefaultRouter()
# router.register(r'api/employees', EmployeeViewSet, basename='employee')

urlpatterns = [
    path('api/employees/', EmployeeAPIView.as_view(), name='employee-list-create'),
    path('api/employees/<int:id>/', EmployeeDetailAPIView.as_view(), name='employee-detail'),
    # path('', include(router.urls)),
]