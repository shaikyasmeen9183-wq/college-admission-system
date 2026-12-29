from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Application, Payment

def home(request):
    courses = Course.objects.all()
    return render(request, 'home.html', {'courses': courses})

def apply(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        course = Course.objects.get(id=request.POST.get('course'))
        Application.objects.create(
            student_name=request.POST.get('student_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            course=course,
            marks=request.POST.get('marks'),
            document=request.FILES.get('document'),
        )
        return render(request, 'success.html')
    return render(request, 'apply.html', {'courses': courses})

def dashboard(request):
    apps = Application.objects.all()
    total = apps.count()
    enrolled = apps.filter(status='Enrolled').count()
    approved = apps.filter(status='Approved').count()
    pending = apps.filter(status='Pending').count()
    total_fees = sum(p.amount for p in Payment.objects.all())
    return render(request, 'dashboard.html', {
        'applications': apps,
        'total': total,
        'enrolled': enrolled,
        'approved': approved,
        'pending': pending,
        'total_fees': total_fees,
    })

def merit_list(request):
    course_filter = request.GET.get('course')
    apps = Application.objects.all().order_by('-marks')
    courses = Course.objects.all()
    if course_filter:
        apps = apps.filter(course_id=course_filter)
    return render(request, 'merit_list.html', {'applications': apps, 'courses': courses})

def make_payment(request, app_id):
    app = get_object_or_404(Application, id=app_id)
    payment, created = Payment.objects.get_or_create(
        application=app,
        defaults={'amount': app.course.fees, 'status': 'Paid', 'payment_id': f'PAY{app.id}12345'}
    )
    if payment.status != 'Paid':
        payment.status = 'Paid'
        payment.save()
    app.status = 'Approved'
    app.save()
    return render(request, 'payment_success.html', {'app': app, 'payment': payment})

def enroll_student(request, app_id):
    app = get_object_or_404(Application, id=app_id)
    app.status = 'Enrolled'
    app.save()
    return redirect('dashboard')
def verify_document(request, app_id):
    app = get_object_or_404(Application, id=app_id)
    app.is_verified = True
    app.save()
    return redirect('dashboard')