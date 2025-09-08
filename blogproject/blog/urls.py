from django.urls import path
from .views import (
    PostListView, PostDetailView,
    PostCreateView, PostUpdateView, PostDeleteView,
    add_comment, edit_comment, delete_comment
)

urlpatterns = [
    path("", PostListView.as_view(), name="post-list"),  # ✅ this is crucial
    path("<int:pk>/", PostDetailView.as_view(), name="post-detail"),
    path("create/", PostCreateView.as_view(), name="post-create"),
    path("<int:pk>/update/", PostUpdateView.as_view(), name="post-update"),
    path("<int:pk>/delete/", PostDeleteView.as_view(), name="post-delete"),
    path("<int:pk>/comment/add/", add_comment, name="comment-add"),
    path("comment/<int:pk>/edit/", edit_comment, name="comment-edit"),
    path("comment/<int:pk>/delete/", delete_comment, name="comment-delete"),
]
from django.urls import path
from .views import PostListView, PostDetailView, PostCreateView

urlpatterns = [
    path("", PostListView.as_view(), name="post-list"),
    path("post/<int:pk>/", PostDetailView.as_view(), name="post-detail"),
    path("create/", PostCreateView.as_view(), name="post-create"),
]


