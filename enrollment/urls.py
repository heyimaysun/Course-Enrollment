from django.urls import path
from . import views

app_name = 'enrollment'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('enrollment/', views.enrollment_view, name='enrollment'),
    path('course_list/', views.course_list, name='course_list'),
    path('enroll_list/', views.enroll_list, name='enroll_list'),
    path('enroll/<int:course_id>/', views.enroll, name='enroll'),
    path('add_course/<int:course_id>/', views.add_course, name='add_course'),
    path('student_panel/', views.student_panel, name='student_panel'),


]
