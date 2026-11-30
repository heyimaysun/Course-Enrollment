from django.contrib import admin
from .models import Department, Professor,Course, Major

admin.site.register(Department)
admin.site.register(Professor)
admin.site.register(Course)
admin.site.register(Major)
