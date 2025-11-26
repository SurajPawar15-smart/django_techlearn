from django.db import models

# Create your models here.
# ---------------------- Course Model ----------------------
class Course(models.Model):
    course_name = models.CharField(max_length=150)
    description = models.TextField()
    duration = models.PositiveIntegerField(help_text="Duration in weeks")
    course_image = models.ImageField(upload_to='course_images/')

    def __str__(self):
        return self.course_name


# ---------------------- Trainer Model ----------------------
class Trainer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    expertise = models.CharField(max_length=100)
    trainer_photo = models.ImageField(upload_to='trainer_photos/')

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Trainer"
        verbose_name_plural = "Trainers"


# ---------------------- Student Model ----------------------
class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    is_active = models.BooleanField(default=True)
    enrolled_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Students"
