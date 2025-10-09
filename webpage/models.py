from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
from django.conf import settings

class contact_page(models.Model):
    name=models.CharField(max_length=250)
    email=models.EmailField()
    message=models.TextField()
    added_on=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class UserAccountManager(BaseUserManager):
    def create_user(self, email, name, phone, gender, password=None):
        if not email:
            raise ValueError("Users must have an email address")

        user = self.model(
            email=self.normalize_email(email),
            name=name,
            phone=phone,
            gender=gender,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, phone, gender, password=None):
        user = self.create_user(email, name, phone, gender, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user

class UserAccount(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserAccountManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'phone', 'gender']

    def __str__(self):
        return self.email



class CartItem(models.Model):
    user = models.ForeignKey(UserAccount, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    price = models.FloatField()
    image = models.CharField(max_length=255)
    added_on = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.item_name} (x{self.quantity})"
