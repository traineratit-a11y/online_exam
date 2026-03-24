from django import forms
from .models import CustomUser
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm

class RegisterForm(UserCreationForm):
    username = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your Username...',
            'class': 'form-control'
        })
    )
    email = forms.EmailField(
        required=False,  # optional
        widget=forms.EmailInput(attrs={
            'placeholder': 'Your Email (Optional)...',
            'class': 'form-control'
        })
    )
    password1 = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password...',
            'class': 'form-control'
        })
    )
    password2 = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm Password...',
            'class': 'form-control'
        })
    )
    user_type = forms.CharField(widget=forms.HiddenInput(), initial='customer')

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2', 'user_type']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            return ''
        return email
    
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )