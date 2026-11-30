from django.contrib import messages
from django.shortcuts import render, redirect
from enrollment.models import Course
from accounts.models import Student, SelectedCourse , StudentCourses
from datetime import datetime

def home_view(request):
    return render(request, 'enrollment/home.html')


def enrollment_view(request):
    return render(request, 'enrollment/enrollment.html')


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'enrollment/course_list.html', {'courses': courses})


def enroll_list(request):
    student = request.user.id
    courses = SelectedCourse.objects.filter(student=student,is_finalized=False)
    return render(request, 'enrollment/enroll.html', {'courses': courses})


def add_course(request, course_id):
    student = Student.objects.get(id=request.user.id)
    course = Course.objects.get(id=course_id)
    has_course = SelectedCourse.objects.filter(course=course, student=student).exists()
    taken_course = student.courses.filter(id=course_id).exists()
    course_count = SelectedCourse.objects.filter(student=student,is_finalized=False).count()

    if taken_course or has_course:
        messages.warning(request, 'You have already selected or taken this course.')
    elif course.capacity <= 0:
        messages.error(request, 'This course is full.')
    elif course_count >= 5:
        messages.warning(request, 'You cannot add more courses.')
    else:
        SelectedCourse.objects.create(course=course, student=student)
        course.capacity -= 1
        messages.success(request, f'{course} added successfully.')

    return redirect('enrollment:course_list')


def enroll(request, course_id):
    student = Student.objects.get(id=request.user.id)
    selected_course = SelectedCourse.objects.get(id=course_id)
    course = Course.objects.get(id=selected_course.course_id)
    current_year = datetime.now().year
    current_semester = student.semester
    has_course = StudentCourses.objects.filter(student=student, course=course, semester=current_semester, year=current_year).exists()
    course_count = StudentCourses.objects.filter(student=student, semester=current_semester,is_current=True).count()


    if has_course:
        messages.warning(request, 'You are already enrolled in this course for the current semester.')
    elif course.capacity <= 0:
        messages.warning(request, 'This course is full.')
    elif course_count <= 5:
        student.courses.add(course)
        selected_course.is_finalized = True
        selected_course.save()
        StudentCourses.objects.create(student=student,course=course,semester=current_semester,year=current_year, is_current=True )
        course.capacity -= 1
        course.save()
        messages.success(request, f'enrolled in {course.name} successfully')
    else:
        messages.warning(request, 'You cannot take more courses.')
    return redirect('enrollment:student_panel')




def student_panel(request):
    student = Student.objects.get(student_id=request.user.student_id)
    current_semester = student.semester

    # Query for current semester courses
    current_courses = StudentCourses.objects.filter(
        student=student,
        semester=current_semester, is_current=True,
    ).select_related('course')

    # Query for past semester courses
    past_courses = StudentCourses.objects.filter(
        student=student,
        semester__lt=current_semester,is_current=False,
    ).select_related('course').order_by('semester','year')


    return render(request, 'enrollment/student_panel.html', {
        'student': student,
        'current_courses': current_courses,
        'past_courses': past_courses,
    })


