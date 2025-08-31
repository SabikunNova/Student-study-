
# dashboard/models.py

# accounts/models.py

# from django.db import models
# from django.contrib.auth.models import User

# class StudentPortal(models.Model):
#     name = models.CharField(max_length=100)
#     roll = models.IntegerField(unique=True)
#     email = models.EmailField()
#     department = models.CharField(max_length=50)

#     def __str__(self):
#         return self.name



# Create your models here.

from django.db import models
from django.contrib.auth.models import User

class StudentPortal(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=50)
    year = models.CharField(max_length=20)
    profile_picture = models.ImageField(upload_to='profile_pics/', default='profile2.png')

    def __str__(self):
        return self.user.username

class Todo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    is_finished = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Homework(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    is_finished = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Review(models.Model):
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Review by {self.user.username} - {self.rating} stars"
    
    class Meta:
        ordering = ['-created_at']

# Model to store YouTube videos viewed in the student portal
class YouTubeVideo(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField()
    description = models.TextField(blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Wikipedia(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField()
    summary = models.TextField(blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
