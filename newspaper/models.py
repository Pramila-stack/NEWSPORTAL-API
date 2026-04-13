from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class TimeStampModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    class Meta:
        abstract = True

class Category(TimeStampModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]
        verbose_name = "category"
        verbose_name_plural = "Categories"

class Tag(TimeStampModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Post(TimeStampModel):
    STATUS_CHOICES = (
        ("active","Active"),
        ("inactive","Inactive"),
    )
    name = models.CharField(max_length=255)
    description = models.TextField()
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    status = models.CharField(max_length=10,choices=STATUS_CHOICES,default="active")
    featured_image = models.ImageField(upload_to="post_images/%Y/%m/%d",blank=False)
    breaking_news = models.BooleanField(default=False)
    views_count = models.PositiveBigIntegerField(default=0)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    tag = models.ManyToManyField(Tag)
    published_at = models.DateTimeField(auto_now=True,blank=True,null=True)

    def __str__(self):
        return self.name
    
class Advertisement(TimeStampModel):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to="advertisements/%Y/%m/%d",blank=False)

    def __str__(self):
        return self.name
    
class UserProfile(TimeStampModel):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    image = models.ImageField(upload_to="user_images/%Y/%m/%d",blank=False)

    def __str__(self):
        return self.user.username

class OurTeam(TimeStampModel):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to="our_team/",blank=False)
    position = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.name
    
class Contact(TimeStampModel):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()

    def __str__(self):
        return self.name

