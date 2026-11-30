from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Major(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, default=0)

    def __str__(self):
        return self.name


class Professor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(default='')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, default=1)
    major = models.ManyToManyField(Major, related_name='professor')

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    professor = models.ManyToManyField(Professor, related_name='course')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, default=1)
    major = models.ForeignKey(Major, on_delete=models.CASCADE, default=1)
    capacity = models.IntegerField(default=0)

    def __str__(self):
        return self.name