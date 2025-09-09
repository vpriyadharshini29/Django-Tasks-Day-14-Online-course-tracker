from django.shortcuts import render, redirect
from courses.models import Course, Instructor
from courses.forms import CourseForm

def home(request):
    courses = Course.objects.all()
    instructors = Instructor.objects.all()

    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")  # refresh after adding
    else:
        form = CourseForm()

    return render(request, "home.html", {
        "courses": courses,
        "instructors": instructors,
        "form": form,
    })
