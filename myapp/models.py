# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

class CustomUser(AbstractUser):
    
    USER_TYPE_CHOICES = (
        ('admin', 'Admin'),
        ('instructor', 'Instructor'),
        ('customer', 'Customer'),
    )

    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)



class Department(models.Model):

    DEPARTMENT_TYPE_CHOICES = (
    ('cs', 'Computer Science'),
    ('commerce', 'Commerce'),
    ('design', 'Web Design'),
    ('web_dev', 'Web Development'),
    ('frontend', 'Front End'),
    ('backend', 'Back End'),
    )

    name = models.CharField(max_length=100)
    department_type = models.CharField(max_length=50, choices=DEPARTMENT_TYPE_CHOICES)

    def __str__(self):
        return self.name
    
class Course(models.Model):
    course_name = models.CharField(max_length=200)
    course_code = models.CharField(max_length=20, unique=True)
    duration = models.CharField(max_length=50)  # Example: "3 Months", "6 Weeks"
    
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    description = models.TextField(blank=True, null=True)
    price = models.IntegerField(default=0)

    def __str__(self):
        return self.course_name


class Order(models.Model):
    PAYMENT_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('UPI', 'UPI / Online Payment'),
        ('BANK', 'Bank Transfer'),
        ('CARD', 'Credit / Debit Card'),
        ('PAYPAL', 'Paypal'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    address = models.TextField()
    state = models.CharField(max_length=100)
    pin_code = models.CharField(max_length=10)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    notes = models.TextField(blank=True, null=True)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='COD')
    total_price = models.IntegerField()
    ordered_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'course')  # <-- Prevents duplicate orders

    def __str__(self):
        return f"{self.user.username} - {self.course.course_name}"
    
    @classmethod
    def get_payment_choices(cls):
        return cls.PAYMENT_CHOICES
    
class Question(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    marks = models.PositiveIntegerField(default=1)  # marks for the question

    def __str__(self):
        return f"{self.course.course_name} - {self.text[:50]}"
    
class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)  # True for the correct answer

    def __str__(self):
        return f"{self.question.text[:30]} - {self.text}"

class UserExam(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    score = models.FloatField(default=0)
    attempted_at = models.DateTimeField(auto_now_add=True)

class UserAnswer(models.Model):
    user_exam = models.ForeignKey(UserExam, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(Option, on_delete=models.CASCADE)


class Instructor(models.Model):
    # Optional link to a user account
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True,verbose_name="User Account")
    
    name = models.CharField(max_length=150, verbose_name="Full Name")
    qualification = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(unique=True, verbose_name="Email Address")
    phone = models.CharField(max_length=20, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Instructor"
        verbose_name_plural = "Instructors"
        ordering = ['name']

    def __str__(self):
        return self.name