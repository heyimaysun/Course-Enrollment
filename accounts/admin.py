from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .forms import UserCreationForm, UserChangeForm
from .models import Student, SelectedCourse, StudentCourses
from django.contrib.auth.models import Group


class UserAdmin(BaseUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm

    list_display = ('student_id', 'email', 'name')
    list_filter = ('is_active',)

    fieldsets = (
        ('Main', {'fields': ('student_id', 'semester', 'department', 'password', 'gpa', 'courses')}),
    )

    add_fieldsets = (
        (None, {'fields': ('student_id', 'email', 'name', 'password1', 'password2')}),
    )

    search_fields = ('email', 'name')
    ordering = ('name',)
    filter_horizontal = ()


admin.site.unregister(Group)
admin.site.register(Student, UserAdmin)
admin.site.register(SelectedCourse)
admin.site.register(StudentCourses)
