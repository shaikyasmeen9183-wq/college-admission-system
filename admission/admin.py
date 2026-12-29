from django.contrib import admin
from .models import AcademicYear, Course, Application, Payment

@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ['year', 'is_active']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'fees', 'duration', 'seats', 'academic_year']

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'email', 'course', 'marks', 'status', 'applied_on']
    list_filter = ['course', 'status']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['application', 'amount', 'status', 'paid_on']