from rest_framework import serializers
from .models import Post , Comment
from rest_framework.exceptions import ValidationError


class PostListDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = 'author title body created_at updated_at is_published'.split()


class PostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = 'author title body created_at updated_at is_published comments'.split()

class CommentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

