from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('apply/',views.apply,name='apply'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('merit-list/', views.merit_list, name='merit_list'),
    path('pay/<int:app_id>/', views.make_payment, name='make_payment'),
    path('enroll/<int:app_id>/', views.enroll_student, name='enroll_student'),
    path('verify/<int:app_id>/', views.verify_document, name='verify_document'),
]
