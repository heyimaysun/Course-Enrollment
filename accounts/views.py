from django.shortcuts import render, redirect
from .forms import UserRegistrationForm, UserLoginForm , VerifyCodeForm
from .models import Student,OtpCode
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
import random
from django.core.mail import send_mail
from django.utils.timezone import now


def send_verification_code(email):
    random_code = random.randint(1000, 9999)
    subject = 'Verification code'
    message = f'Your code: {random_code}'
    from_email = 'bazgardanipass@gmail.com'
    recipient_list = [email]
    send_mail(subject, message, from_email, recipient_list)
    OtpCode.objects.update_or_create(email=email, code=random_code)


def user_register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            send_verification_code(form.cleaned_data['email'])
            request.session['user_registration_info'] = {
                'student_id': form.cleaned_data['student_id'],
                'email': form.cleaned_data['email'],
                'name': form.cleaned_data['name'],
                'password': form.cleaned_data['password'],
            }
        messages.success(request, 'we sent you a code', 'success')
        return redirect('accounts:verify_code')
    else:
        form = UserRegistrationForm()
        return render(request, 'accounts/register.html', {'form': form})


def verify_code(request):
    if request.method == 'POST':
        user_session = request.session.get('user_registration_info')
        try:
            code_instance = OtpCode.objects.get(email=user_session['email'])
        except OtpCode.DoesNotExist:
            messages.error(request, 'User session information is invalid.', 'danger')
            return redirect('accounts:verify_code')

        form = VerifyCodeForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data
            current_time = now()
            if cd['code'] == code_instance.code and (current_time - code_instance.created).total_seconds() <= 60:
                Student.objects.create_user(user_session['student_id'], user_session['email'],user_session['name'], user_session['password'])
                code_instance.delete()
                messages.success(request, 'You have successfully registered.', 'success')
                return redirect('enrollment:home')

            elif cd['code'] == code_instance.code and (current_time - code_instance.created).total_seconds() > 60:
                messages.error(request, 'timeout. ask for a new code', 'danger')
                return redirect('accounts:verify_code')

        else:
            messages.error(request, 'Form data is invalid.', 'danger')
            return redirect('accounts:verify_code')
    else:
        form = VerifyCodeForm()
        return render(request, 'accounts/verify.html', {'form': form})


def resend_code(request):
    user_session = request.session.get('user_registration_info')
    try:
        code_instance = OtpCode.objects.get(email=user_session['email'])
        code_instance.delete()
    except OtpCode.DoesNotExist:
        messages.error(request, 'invalid.', 'danger')
        return redirect('accounts:verify_code')

    send_verification_code(user_session['email'])
    messages.success(request, 'We sent you a new code', 'success')
    return redirect('accounts:verify_code')


def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            student = authenticate(request, student_id=cd['student_id'], password=cd['password'])
            if student is not None:
                login(request, student)
                messages.success(request, 'logged in', 'success')
                return redirect('enrollment:home')
            else:
                messages.error(request, 'wrong username and password combination', 'danger')
    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, 'logged out', 'success')
    return redirect('enrollment:home')
