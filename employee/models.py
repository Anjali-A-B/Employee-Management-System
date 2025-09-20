from django.db import models
from django.contrib.auth.models import User


class AdminProfile(models.Model):
    admin_id = models.AutoField(primary_key=True)
    admin_name = models.CharField(max_length=50,null=True)
    username = models.CharField(max_length=20,default='')
    password = models.CharField(max_length=20,default='')


class EmployeeProfile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    DEPARTMENT_CHOICES = [
        ('Physics', 'Physics'),
        ('Mathematics', 'Mathematics'),
        ('Computer Science', 'Computer Science'),
        ('Chemistry', 'Chemistry'),
        ('Economics', 'Economics'),
        ('History', 'History'),
        ('Politics', 'Politics'),
        ('English', 'English'),
        ('Hindi', 'Hindi'),
        ('Malayalam', 'Malayalam'),
        ('Sanskrit', 'Sanskrit'),
        ('Botany', 'Botany'),
        ('Statistics', 'Statistics'),
        ('Zoology', 'Zoology'),
        ('Commerce', 'Commerce'),
        ('Physical Education', 'Physical Education'),
    ]

    STATUS_CHOICES = [
        ('working', 'Working'),
        ('retired', 'Retired'),
        ('leave', 'On Leave'),
        ('transfer', 'Transferred'),
    ]

    employee_id = models.CharField(primary_key=True, max_length=20, unique=True)
    employee_name = models.CharField(max_length=50)
    profile_picture = models.FileField(upload_to='profile/', null=True, blank=True)
    email = models.EmailField(max_length=50, blank=True, null=True)
    phone_number = models.CharField(max_length=10, blank=True, null=True)
    aadhar_number = models.CharField(max_length=12, blank=True, null=True)
    department = models.CharField(max_length=30, choices=DEPARTMENT_CHOICES, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    date_of_joining = models.DateField(null=True, blank=True)
    current_address = models.TextField(max_length=30, blank=True, null=True)
    residential_address = models.TextField(max_length=30, blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    salary = models.CharField(max_length=10, null=True, blank=True)
    cv = models.FileField(upload_to='cv/', null=True, blank=True)
    username = models.CharField(max_length=20,default='')
    password = models.CharField(max_length=20,default='')

    
    def __str__(self):
        return self.employee_name

class Event(models.Model):
    EVENT_TYPES = [
        ('Orientation', 'Orientation'),
        ('Refresher Course', 'Refresher Course'),
        ('Valuation', 'Valuation'),
        ('Conference', 'Conference'),
        ('Workshop', 'Workshop'),
        ('Seminar', 'Seminar'),
        ('Other', 'Other'),
    ]

    ROLES = [
        ('Resource Person', 'Resource Person'),
        ('Organizer', 'Organizer'),
        ('Speaker', 'Speaker'),
        ('Participant', 'Participant'),
    ]
    event_id = models.AutoField(primary_key=True)
    employee_id = models.CharField(max_length=20,default='')
    employee_name = models.CharField(max_length=50)
    event_name = models.CharField(max_length=255)
    date = models.DateField()
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES, default='Other')
    role = models.CharField(max_length=20, choices=ROLES, default='Participant')
    venue = models.CharField(max_length=100)
    description = models.TextField()
    certificate = models.FileField(upload_to='certificates/')

    def __str__(self):
        return self.event_name
