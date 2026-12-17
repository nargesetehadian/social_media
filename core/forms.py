from django import forms
from .models import Post , Comment

class PostUpdateform(forms.ModelForm):
    class Meta:
        model= Post
        fields= ('body' ,)

        widgets = {
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Write your content...'
            })
            }


class CreatePostForm(forms.ModelForm):
    class Meta:
        model= Post
        fields= ('body' ,)
        widgets = {
                    'body': forms.Textarea(attrs={
                        'class': 'form-control',
                        'rows': 5,
                        'placeholder': 'Write your content...'
                    })
                    }
class CommentCreateForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields= ('body' ,)
        widgets = {
                    'body': forms.Textarea(attrs={
                        'class': 'form-control',
                        'rows': 5,
                        'placeholder': 'Write your content...'
                    })
                    }

class CommentReply(forms.ModelForm):
    class Meta:
        model= Comment
        fields= ('body' ,)


class Search(forms.Form):
    search= forms.CharField()
    class Meta:
        widgets = {
                            'body': forms.Textarea(attrs={
                                'class': 'form-control',
                                'rows': 5,
                                'placeholder': 'Write your content...'
                            })
                            }
    