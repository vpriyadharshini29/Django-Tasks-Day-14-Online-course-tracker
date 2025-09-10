from rest_framework import serializers
from .models import Course, Instructor

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = ["id", "name", "email"]


# serializers.py
class CourseSerializer(serializers.ModelSerializer):
    total_lessons = serializers.SerializerMethodField()
    instructor = serializers.PrimaryKeyRelatedField(queryset=Instructor.objects.all())

    class Meta:
        model = Course
        fields = ["id", "title", "description", "total_lessons", "instructor"]


    def get_total_lessons(self, obj):
        return obj.total_lessons or 0

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Course title cannot be empty")
        return value
