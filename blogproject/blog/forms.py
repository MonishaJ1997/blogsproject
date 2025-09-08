from django import forms
from .models import Comment, Post

class SearchForm(forms.Form):
    q = forms.CharField(required=False, label='Search', max_length=200)

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows':3, 'placeholder':'Add a comment...'})
        }

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'slug', 'content', 'image', 'categories', 'is_published']
