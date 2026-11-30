from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, student_id, email, name, password):
        if not student_id:
            raise ValueError('user must have phone number')

        if not email:
            raise ValueError('user must have email')

        user = self.model(student_id=student_id, email=email, name=name)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, student_id, email, name, password):
        user = self.create_user(student_id, email, name, password)
        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user
