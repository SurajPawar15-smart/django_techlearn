from django.contrib import admin
from .models import Course, Trainer, Student


# ------------------ Course Admin ------------------
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("course_name", "duration", "image_preview")
    search_fields = ("course_name",)
    list_filter = ("duration",)
    
    # To show image in admin panel
    def image_preview(self, obj):
        if obj.course_image:
            return f"🖼️ {obj.course_image.url}"
        return "No Image"
    image_preview.short_description = "Course Image"


# ------------------ Trainer Admin ------------------
@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "expertise", "photo_preview")
    search_fields = ("first_name", "last_name", "email", "expertise")
    list_filter = ("expertise",)
    
    def photo_preview(self, obj):
        if obj.trainer_photo:
            return f"🖼️ {obj.trainer_photo.url}"
        return "No Photo"
    photo_preview.short_description = "Trainer Photo"


# ------------------ Student Admin ------------------
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "is_active", "enrolled_course", "trainer")
    search_fields = ("first_name", "last_name", "email")
    list_filter = ("is_active", "enrolled_course")
    list_editable = ("is_active",)

    # Display dropdowns with course + trainer
    autocomplete_fields = ("enrolled_course", "trainer")
