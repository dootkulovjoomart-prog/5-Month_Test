from rest_framework.response import Response
from .models import Post , Comment
from .serializers import PostListSerializer , CommentListSerializer, PostListDetailSerializer
from rest_framework.generics import ListAPIView , RetrieveUpdateDestroyAPIView , CreateAPIView
from rest_framework.pagination import PageNumberPagination

from .permissions import IsAuthor
from rest_framework.permissions import IsAuthenticated

class PostAPIView(ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    pagination_class = PageNumberPagination

class CreatePostAPIView(CreateAPIView):
    
    queryset = Post.objects.all()
    serializer_class = PostListDetailSerializer
    pagination_class = PageNumberPagination
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(author = self.request.user)


class PostDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    lookup_field = 'id'
    permission_classes = [IsAuthor , IsAuthenticated]

class CommentAPIView(ListAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentListSerializer
    pagination_class = PageNumberPagination


class CreateCommentAPIView(CreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentListSerializer
    pagination_class = PageNumberPagination
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author = self.request.user)


    

class CommentDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentListSerializer
    lookup_field = 'id'
    permission_classes = [IsAuthenticated , IsAuthor]


