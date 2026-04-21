from django.urls import path 
from .views import PostAPIView , PostDetailAPIView , CommentAPIView , CommentDetailAPIView , CreatePostAPIView , CreateCommentAPIView

urlpatterns = [
    path('api/v1/Posts/', PostAPIView.as_view()),
    path('api/v1/Posts/create/', CreatePostAPIView.as_view()),
    path('api/v1/Posts/<int:id>/', PostDetailAPIView.as_view()),
    path('api/v1/Comments/', CommentAPIView.as_view()),
    path('api/v1/Comments/create/', CreateCommentAPIView.as_view()),
    path('api/v1/Comments/<int:id>/', CommentDetailAPIView.as_view())
]