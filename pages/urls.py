from django.urls import path
from .views import PagesView, PageView, PageCreateView, PageUpdateView, PageDeleteView

urlpatterns = [
    path('', PagesView.as_view(), name='pages'),
    path('<int:pk>/<slug:slug>/', PageView.as_view(), name='page'),
    path('create/', PageCreateView.as_view(), name='page_create'),
    path('update/<int:pk>/', PageUpdateView.as_view(), name='page_update'),
    path('delete/<int:pk>/', PageDeleteView.as_view(), name='page_delete'),
]