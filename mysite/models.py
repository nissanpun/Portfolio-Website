from django.db import models
#models are used to create the database tables for your application. Each model corresponds to a single table in the database, and each attribute of the model corresponds to a column in that table.
# Create your models here.

# dob, profile_image, email, qualifications, experience, certifications, bio
# is_student, hobbies

class MyDetails(models.Model):
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50)
    address = models.CharField(max_length=100)
    dob = models.DateField()
    profile_image = models.ImageField()
    email = models.EmailField()
    bio = models.TextField()
    is_student = models.BooleanField(default=True)
    hobbies = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.first_name + " " + self.last_name

class Qualification(models.Model):
    title = models.CharField(max_length=250)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    institution = models.CharField(max_length=250)

    def __str__(self):
        return self.title

class Experience(models.Model):
    
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    company = models.CharField(max_length=250 ,blank=True, null=True)
    skills = models.TextField()
    position = models.CharField(max_length=250)
    is_current = models.BooleanField(default=False)

    def __str__(self):
        return self.company 

class Certification(models.Model):
    title = models.CharField(max_length=250)
    institution = models.CharField(max_length=250)
    year = models.DateField(blank=True, null=True)
    organization = models.CharField(max_length=250)

    def __str__(self):
        return self.title

