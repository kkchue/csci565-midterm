from django import forms
from django.core import validators
from django.contrib.auth.models import User


FILES = set('abcdefgh')
RANKS = set('12345678')


def validate_square(value):
    value = value.lower().strip()
    if len(value) != 2 or value[0] not in FILES or value[1] not in RANKS:
        raise forms.ValidationError('Use chess square format like e2.')


class MoveForm(forms.Form):
    source = forms.CharField(
        min_length=2,
        max_length=2,
        strip=True,
        widget=forms.TextInput(attrs={'placeholder': 'e2', 'style': 'font-size:small'}),
        validators=[validators.MinLengthValidator(2), validators.MaxLengthValidator(2), validate_square],
    )
    destination = forms.CharField(
        min_length=2,
        max_length=2,
        strip=True,
        widget=forms.TextInput(attrs={'placeholder': 'e4', 'style': 'font-size:small'}),
        validators=[validators.MinLengthValidator(2), validators.MaxLengthValidator(2), validate_square],
    )

    def clean_source(self):
        return self.cleaned_data['source'].lower().strip()

    def clean_destination(self):
        return self.cleaned_data['destination'].lower().strip()


class JoinForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}))
    email = forms.CharField(required=False, widget=forms.TextInput(attrs={'size': '30'}))

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email', 'password')
        help_texts = {'username': None}


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput())
