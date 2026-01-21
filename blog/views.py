from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import user_passes_test
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseForbidden
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm


class AutorRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.autor != request.user:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)
    

def es_staff(user):
    return user.is_staff


@user_passes_test(es_staff)
def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = AutorForm()

    return render(request, "blog/autor_form.html", {"form": form})


@user_passes_test(es_staff)
def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = CategoriaForm()

    return render(request, "blog/categoria_form.html", {"form": form})

def about(request):
    return render(request, "blog/about.html")

def inicio(request):
    return render(request, "blog/inicio.html")

def buscar_post(request):
    form = BuscarPostForm(request.GET)
    resultados = []

    if form.is_valid():
        titulo = form.cleaned_data.get("titulo")
        if titulo:
            resultados = Post.objects.filter(titulo__icontains=titulo)

    return render(
        request,
        "blog/resultados_post.html",
        {"form": form, "resultados": resultados},
    )

class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"

class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "blog/post_form.html"
    fields = ["titulo", "contenido", "imagen", "categoria"]
    success_url = reverse_lazy("post_list")

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)
    
class PostUpdateView(LoginRequiredMixin, AutorRequiredMixin, UpdateView):
    model = Post
    template_name = "blog/post_form.html"
    fields = ["titulo", "contenido", "imagen", "categoria"]
    success_url = reverse_lazy("post_list")

class PostDeleteView(LoginRequiredMixin, AutorRequiredMixin, DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy("post_list")







