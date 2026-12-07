from django import forms
from .models import StudentProfile, ProfileResource

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = [
            'profile_picture',
            'bio',
            'department',
            'skills_to_teach',
            'skills_to_learn',
        ]
        widgets = {
            'bio': forms.Textarea(attrs={
                'placeholder': 'Write something about yourself',
                'rows': 4
            }),

            'department': forms.TextInput(attrs={
                'placeholder': 'Example: Information Technology'
            }),

            'skills_to_teach': forms.Textarea(attrs={
                'placeholder': 'Example: Python, Java, HTML, SQL',
                'rows': 3
            }),

            'skills_to_learn': forms.Textarea(attrs={
                'placeholder': 'Example: Django, React, Machine Learning',
                'rows': 3
            }),
        }


class ProfileResourceForm(forms.ModelForm):

    class Meta:
        model = ProfileResource

        fields = [
            'title',
            'resource_type',
            'file',
        ]

    def clean_file(self):
        uploaded_file = self.cleaned_data.get('file')

        allowed_extensions = [
            '.pdf', '.png', '.jpg', '.jpeg',
            '.docx', '.pptx'
        ]

        if uploaded_file:
            import os

            extension = os.path.splitext(
                uploaded_file.name
            )[1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    'Unsupported file type. Upload PDF, image, DOCX or PPTX.'
                )

        return uploaded_file
