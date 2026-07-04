from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

FIELD_STYLE = {
    'class': 'w-full px-4 py-3 rounded-xl text-sm outline-none border transition-colors',
    'style': 'background:#1e293b; border-color:#334155; color:white;',
}

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        **FIELD_STYLE, 'placeholder': 'Email address'
    }))

    class Meta:
        model  = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {
            'username':  'Choose a username',
            'password1': 'Create password',
            'password2': 'Confirm password',
        }
        for name, field in self.fields.items():
            field.widget.attrs.update({
                **FIELD_STYLE,
                'placeholder': placeholders.get(name, ''),
            })


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {'username': 'Your username', 'password': 'Your password'}
        for name, field in self.fields.items():
            field.widget.attrs.update({
                **FIELD_STYLE,
                'placeholder': placeholders.get(name, ''),
            })