from django.urls import path
from .views import CourseListCreateView, CourseDetailView, instructor_list_create

urlpatterns = [
    path('courses/', CourseListCreateView.as_view(), name='course-list-create'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'),
    path('instructors/', instructor_list_create, name='instructor-list-create'),
]
