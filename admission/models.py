from django.db import models

class AcademicYear(models.Model):
    year = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.year

class Course(models.Model):
    name = models.CharField(max_length=100)
    fees = models.IntegerField(default=0)
    duration = models.CharField(max_length=50, default='4 Years')
    seats = models.IntegerField(default=60)
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name

class Application(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Enrolled','Enrolled'),
    ]
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    is_verified = models.BooleanField(default=False)
    document = models.FileField(upload_to='documents/', blank=True, null=True)
    marks = models.IntegerField(default=0)
    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.course.name}"

class Payment(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE)
    amount = models.IntegerField(default=500)
    status = models.CharField(max_length=20, default='Pending')
    payment_id = models.CharField(max_length=100, blank=True)
    paid_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application.student_name} - {self.status}"