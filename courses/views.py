from django.shortcuts import render
from rest_framework import generics
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import AllowAny
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.response import Response
from .models import Course, Instructor
from .serializers import CourseSerializer, InstructorSerializer

# ---------- CSRF Exempt Authentication for dev ----------
class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return  # bypass CSRF for development


# ---------- CBV for Courses ----------
class CourseListCreateView(generics.ListCreateAPIView):
    serializer_class = CourseSerializer
    permission_classes = [AllowAny]
    authentication_classes = [CsrfExemptSessionAuthentication]

    def get_queryset(self):
        queryset = Course.objects.all()
        instructor_id = self.request.query_params.get("instructor_id")
        if instructor_id:
            queryset = queryset.filter(instructor_id=instructor_id)
        return queryset


class CourseRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [AllowAny]
    authentication_classes = [CsrfExemptSessionAuthentication]


# ---------- FBV for Instructors ----------
@api_view(["GET", "POST"])
@permission_classes([AllowAny])
@authentication_classes([CsrfExemptSessionAuthentication])
def instructor_list_create(request):
    if request.method == "GET":
        instructors = Instructor.objects.all()
        serializer = InstructorSerializer(instructors, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        print("POST data:", request.data)  # debug
        serializer = InstructorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        print("Errors:", serializer.errors)
        return Response(serializer.errors, status=400)


# ---------- Home Page ----------
def home(request):
    return render(request, "home.html")
