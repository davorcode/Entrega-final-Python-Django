from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
)
from . import views
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("autor/nuevo/", views.crear_autor, name="crear_autor"),
    path("categoria/nueva/", views.crear_categoria, name="crear_categoria"),
    path("posts/", views.PostListView.as_view(), name="post_list"),
    path("posts/<int:pk>/", views.PostDetailView.as_view(), name="post_detail"),
    path("posts/nuevo/", views.PostCreateView.as_view(), name="post_create"),
    path("posts/<int:pk>/editar/", views.PostUpdateView.as_view(), name="post_update"),
    path("posts/<int:pk>/borrar/", views.PostDeleteView.as_view(), name="post_delete"),
    path("about/", views.about, name="about"),
    path("buscar/", views.buscar_post, name="buscar_post"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)







