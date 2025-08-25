from django_filters import FilterSet
from .models import *


class CourseFilter(FilterSet):
    class Meta:
        model = Course
        fields = {
            'category': ['exact'],
            'level': ['exact'],
            'price': ['gt', 'lt']

        }

class ReviewFilter(FilterSet):
    class Meta:
        model = Review
        fields = {
            'course': ['exact'],
            'user': ['exact'],
            'rating': ['gt', 'lt']

        }