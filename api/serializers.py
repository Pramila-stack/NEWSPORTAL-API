from django.contrib.auth.models import Group, User
from newspaper.models import Advertisement, Category, Contact, OurTeam, Post, Tag
from rest_framework import serializers


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "groups","first_name","last_name"]


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id", "name"]

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            "id",
            "name",
            "description",
            "featured_image",
            "status",
            "tag",
            "category",
            #Read only.
            "author",
            "views_count",
            "published_at"
        ]

        extra_kwargs = {
            "author":{"read_only":True},
            "views_count":{"read_only":True},
            "published_at":{"read_only":True},
        }
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = "__all__"


class PostPublishSerializer(serializers.Serializer):
    id = serializers.IntegerField() 

class OurTeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = OurTeam
        fields = "__all__"

class AdvertisementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advertisement
        fields = "__all__"




