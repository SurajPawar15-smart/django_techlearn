from django.shortcuts import render
from .models import Course, Trainer, Student

# ------------------ Home Page ------------------
def home(request):
    context = {
        "total_courses": Course.objects.count(),
        "total_trainers": Trainer.objects.count(),
        "total_students": Student.objects.count(),
    }
    return render(request, "academy/home.html", context)


# ------------------ Course List Page ------------------
def course_list(request):
    courses = Course.objects.all()
    return render(request, "academy/course_list.html", {"courses": courses})


# ------------------ Trainer List Page ------------------
def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, "academy/trainer_list.html", {"trainers": trainers})


# ------------------ Student List Page ------------------
def student_list(request):
    students = Student.objects.all()
    return render(request, "academy/student_list.html", {"students": students})
