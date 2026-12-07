from django import forms
from django.contrib.auth.models import User
from django.utils import timezone


class ProfileUpdateForm(forms.Form):
    fullname = forms.CharField(max_length=100, label='Full Name')
    email = forms.EmailField(label='Email')
    contactnumber = forms.CharField(max_length=15, label='Contact Number')

    def __init__(self, *args, user, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email__iexact=email).exclude(pk=self.user.pk).exists():
            raise forms.ValidationError('This email address is already in use.')
        return email


class ScheduleMentorshipForm(forms.Form):
    scheduled_for = forms.DateTimeField(
        input_formats=['%Y-%m-%dT%H:%M'],
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local'},
            format='%Y-%m-%dT%H:%M',
        ),
    )

    def clean_scheduled_for(self):
        scheduled_for = self.cleaned_data['scheduled_for']
        if scheduled_for <= timezone.now():
            raise forms.ValidationError('Choose a future date and time.')
        return scheduled_for
