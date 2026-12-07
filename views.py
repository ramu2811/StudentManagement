from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, UpdateView
from django.views.generic.edit import CreateView, DeleteView
from django.urls import reverse_lazy
from .models import StudentProfile, ProfileResource
from .form import StudentProfileForm, ProfileResourceForm


class ProfileLoginRequiredMixin(LoginRequiredMixin):
    login_url = 'login'


# View student profile
class ProfileDetailView(
    ProfileLoginRequiredMixin,
    TemplateView
):

    template_name = 'profiles/profile_detail.html'

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        profile, created = StudentProfile.objects.get_or_create(
            user=self.request.user
        )

        resources = ProfileResource.objects.filter(
            user=self.request.user
        ).order_by('-uploaded_at')

        context['profile'] = profile
        context['resources'] = resources

        return context


# Create or update student profile
class ProfileUpdateView(
    ProfileLoginRequiredMixin,
    UpdateView
):

    model = StudentProfile
    form_class = StudentProfileForm

    template_name = 'profiles/profile_form.html'

    success_url = reverse_lazy('profile-detail')

    def get_object(self, queryset=None):

        profile, created = StudentProfile.objects.get_or_create(
            user=self.request.user
        )

        return profile


# Upload certificate or project sample
class ResourceCreateView(
    ProfileLoginRequiredMixin,
    CreateView
):

    model = ProfileResource
    form_class = ProfileResourceForm

    template_name = 'profiles/Resource_form.html'

    success_url = reverse_lazy('profile-detail')

    def form_valid(self, form):

        form.instance.user = self.request.user

        return super().form_valid(form)


# Delete certificate or project sample
class ResourceDeleteView(
    ProfileLoginRequiredMixin,
    DeleteView
):

    model = ProfileResource

    template_name = 'profiles/Resource_confirm.html'

    success_url = reverse_lazy('profile-detail')

    def get_queryset(self):

        return ProfileResource.objects.filter(
            user=self.request.user
        )


# Create your views here.
