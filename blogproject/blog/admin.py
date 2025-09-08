from django.contrib import admin
from .models import Post, Comment, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "is_published", "created_at")
    list_filter = ("author", "is_published", "created_at", "categories")
    search_fields = ("title", "content")
    prepopulated_fields = {"slug": ("title",)}  # Post has a slug


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "post", "user", "text", "created_at")
    list_filter = ("created_at", "user")
    search_fields = ("text",)
