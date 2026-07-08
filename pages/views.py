from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Page
from .mixins import StaffRequiredMixin  # <--- Importamos tu nuevo Mixin


# 1. LISTADO (Acceso público)
class PagesView(ListView):
    model = Page
    template_name = 'pages/pages.html'
    context_object_name = 'pages'


# 2. DETALLE (Acceso público)
class PageView(DetailView):
    model = Page
    template_name = 'pages/page.html'
    context_object_name = 'page'


# 3. CREAR (Protegido con el Mixin)
class PageCreateView(StaffRequiredMixin, CreateView):
    model = Page
    template_name = 'pages/page_form.html'
    fields = ['title', 'content', 'order']
    success_url = reverse_lazy('pages')


# 4. ACTUALIZAR (Protegido con el Mixin)
class PageUpdateView(StaffRequiredMixin, UpdateView):
    model = Page
    template_name = 'pages/page_form.html'
    fields = ['title', 'content', 'order']

    def get_success_url(self):
        return reverse_lazy('page', args=[self.object.id, self.object.title])  # Ajustado al slug de tu url original


# 5. ELIMINAR (Protegido con el Mixin)
class PageDeleteView(StaffRequiredMixin, DeleteView):
    model = Page
    template_name = 'pages/page_confirm_delete.html'
    success_url = reverse_lazy('pages')