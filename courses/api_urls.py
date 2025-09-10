from django.urls import path
from .views import (
    CourseListCreateView,
    CourseRetrieveUpdateDeleteView,
    instructor_list_create,
)

urlpatterns = [
    # Courses (CBV)
    path("courses/", CourseListCreateView.as_view(), name="course-list-create"),
    path("courses/<int:pk>/", CourseRetrieveUpdateDeleteView.as_view(), name="course-detail"),

    # Instructors (FBV)
    path("instructors/", instructor_list_create, name="instructor-list-create"),
]
