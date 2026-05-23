# from rest_framework.pagination import PageNumberPagination
from rest_framework.pagination import LimitOffsetPagination

# class MyPagination(PageNumberPagination):

#     page_size = 5


class MyLimitOffsetPagination(LimitOffsetPagination):

    default_limit = 3
    max_limit = 10