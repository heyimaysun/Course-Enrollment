# Course Enrollment Website

This project is a Django-based web application for students to register for courses, manage their enrollments and view their schedules.

## Features
- **User Authentication**
  - Signup, login, and logout functionality.
- **Course List**
  - see all available courses
  - adding courses
- **Student Panel**
  - displayong all the added courses for student.

- **Admin Panel**
  - Manage users and courses.
  - Custom admin model configuration.
- **Profile Management**
  - Automatic profile creation on user registration.

## Project Structure

```bash
.
├── accounts
│   ├── admin.py                
│   ├── apps.py                 
│   ├── forms.py               
│   ├── models.py               
│   ├── templates/accounts         
│   ├── urls.py                
│   └── views.py 
│               
├── enrollment
│   ├── admin.py                
│   ├── forms.py                
│   ├── models.py                         
│   ├── templates/enrollment    
│   ├── urls.py                 
│   └── views.py                
│ 
├── D
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI entry point
├── manage.py                   # Django's command-line utility
├── db.sqlite3                  # SQLite database file
├
├
├── templates
│   ├── base.html               # Base template
│   └── inc
└──     ├── messages.html
        └── navbar.html
```         
 

## Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/heyimaysun/course-enrollment
   ```

2. Install dependencies:

   ```bash
   python -m venv .env
   source ./.env/bin/activate
   pip install -r requirements.txt
   ```

3. Apply migrations:

   ```bash
   python manage.py migrate
   ```

4. Run the development server:

   ```bash
   python manage.py runserver
   ```

5. Access the site at `http://127.0.0.1:8000/`.


# Course-Enrollment
