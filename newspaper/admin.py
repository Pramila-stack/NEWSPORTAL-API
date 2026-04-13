from django.contrib import admin

from newspaper.models import Advertisement, Category, Contact, OurTeam, Post, Tag, UserProfile

# Register your models here.
admin.site.register(Post)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Advertisement)
admin.site.register(UserProfile)
admin.site.register(OurTeam)
admin.site.register(Contact)