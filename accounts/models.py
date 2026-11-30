from django.db import models
from django.contrib.auth.models import AbstractBaseUser
from .managers import UserManager
from enrollment.models import Course


class Student(AbstractBaseUser):
    student_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    semester = models.IntegerField(default=1)
    major = models.CharField(max_length=100, null=True, blank=True)
    department = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField()
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    gpa = models.FloatField(default=4)
    courses = models.ManyToManyField(Course)
    objects = UserManager()

    USERNAME_FIELD = 'student_id'
    REQUIRED_FIELDS = ['email', 'name']

    def __str__(self):
        return self.name

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True


class SelectedCourse(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    is_finalized = models.BooleanField(default=False)

#in order to track year and semester the student is taking a course
class StudentCourses(models.Model):
      student = models.ForeignKey(Student, on_delete=models.CASCADE)
      course = models.ForeignKey(Course, on_delete=models.CASCADE)
      is_current = models.BooleanField(default=False)
      semester = models.IntegerField()
      year = models.IntegerField()

      def __str__(self):
          return f"{self.student.name} - {self.course.name} ({self.year}, Semester {self.semester})"



class OtpCode(models.Model):
    email = models.EmailField(max_length=255, unique=True, default='')
    code = models.PositiveSmallIntegerField()
    created = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.email} - {self.code} - {self.created}'