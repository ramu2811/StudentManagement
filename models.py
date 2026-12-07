from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='learning_profile',
    )

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True
    )

    bio = models.TextField(blank=True)

    department = models.CharField(
        max_length=100,
        blank=True
    )

    skills_to_teach = models.TextField(blank=True)

    skills_to_learn = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username


class ProfileResource(models.Model):

    RESOURCE_TYPES = [
        ('certificate', 'Certificate'),
        ('project', 'Project Sample'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=150)

    resource_type = models.CharField(
        max_length=20,
        choices=RESOURCE_TYPES
    )

    file = models.FileField(
        upload_to='profile_resources/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class SkillExchangeRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        ACCEPTED = 'accepted', 'Accepted'
        DECLINED = 'declined', 'Declined'

    requester = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='skill_exchange_requests_sent',
    )
    recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='skill_exchange_requests_received',
    )
    skill = models.CharField(max_length=100)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.requester} -> {self.recipient}: {self.skill}'


class MentorshipRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        SCHEDULED = 'scheduled', 'Scheduled'
        DECLINED = 'declined', 'Declined'

    requester = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='mentorship_requests_sent',
    )
    mentor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='mentorship_requests_received',
    )
    skill = models.CharField(max_length=100)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    scheduled_for = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.requester} -> {self.mentor}: {self.skill}'
