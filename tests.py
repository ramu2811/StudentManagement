from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class ProfileRouteTests(TestCase):

    def test_profile_detail_uses_profiles_root(self):
        self.assertEqual(
            reverse('profile-detail'),
            '/profiles/',
        )
        self.assertEqual(
            reverse('legacy_profiles:profile-detail'),
            '/myproject/profiles/',
        )

    def test_authenticated_user_can_open_profiles_root(self):
        user = User.objects.create_user(username='profile-route-user')
        self.client.force_login(user)

        response = self.client.get(reverse('profile-detail'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'About me')
        self.assertContains(response, 'Edit Profile')
        self.assertContains(response, 'Upload Resource')
