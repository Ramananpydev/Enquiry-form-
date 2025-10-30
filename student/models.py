from django.db import models

# Create your models here.

class Enquiry(models.Model):
    COURSE_CHOICES = [
        ('', 'Select course'),  # Empty value for the default option
        ('python', 'Python Fullstack'),
        ('java', 'Java Development'),
        ('ui/ux','Ui/Ux Designer')
    ]
    full_name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10, unique=True)
    email = models.EmailField()
    course = models.CharField(max_length=50,        
            choices=COURSE_CHOICES,
            default='',)

    location = models.CharField(max_length=50)
    branch = models.CharField(max_length=50)
    

    
    def __str__(self):
        return self.full_name

