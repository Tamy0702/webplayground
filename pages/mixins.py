from django.contrib.auth.mixins import UserPassesTestMixin

class StaffRequiredMixin(UserPassesTestMixin):

    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff

    def handle_no_permission(self):
        from django.contrib import messages
        messages.error(self.request, "No tienes permisos para acceder a esta sección.")
        return super().handle_no_permission()