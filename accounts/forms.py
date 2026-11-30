from django import forms
from .models import Student
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField


class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='confirm password', widget=forms.PasswordInput)

    class Meta:
        model = Student
        fields = ('student_id', 'email', 'name')

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password1'] and cd['password2'] and cd['password1'] != cd['password2']:
            raise ValidationError('passwords dont match')
        return cd['password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(help_text="you can change password using <a href=\"../password/\">this "
                                                   "form</a>.")

    class Meta:
        model = Student
        fields = ('student_id', 'email', 'name', 'password')


class UserRegistrationForm(forms.Form):
    student_id = forms.CharField(max_length=11)
    email = forms.EmailField()
    name = forms.CharField(label='name')
    password = forms.CharField(widget=forms.PasswordInput)


class UserLoginForm(forms.Form):
    student_id = forms.CharField(max_length=11)
    password = forms.CharField(widget=forms.PasswordInput)

class VerifyCodeForm(forms.Form):
    code = forms.IntegerField()
