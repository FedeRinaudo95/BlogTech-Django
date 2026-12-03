
from django.shortcuts import render, get_object_or_404
from .models import Post


def lista_posts(request):
    publicaciones = Post.objects.filter(
        estado='publicado'
    ).order_by('-fecha_creacion')

    return render(
        request,
        'posts/lista_posts.html',
        {'publicaciones': publicaciones}
    )


def detalle_post(request, pk):
    post = get_object_or_404(
        Post,
        pk=pk,
        estado='publicado'
    )

    return render(
        request,
        'posts/detalle_post.html',
        {'post': post}
    )

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import PostForm


@login_required
def crear_post(request):
    if request.method == 'POST':
        formulario = PostForm(
            request.POST,
            request.FILES
        )

        if formulario.is_valid():
            post = formulario.save(commit=False)
            post.autor = request.user
            post.save()

            return redirect('lista_posts')

    else:
        formulario = PostForm()

    return render(
        request,
        'posts/crear_post.html',
        {'formulario': formulario}
    )

@login_required
def editar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    # Solo el autor puede editar su publicación
    if post.autor != request.user:
        raise PermissionDenied

    if request.method == 'POST':
        formulario = PostForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_posts')

    else:
        formulario = PostForm(instance=post)

    return render(
        request,
        'posts/editar_post.html',
        {
            'formulario': formulario,
            'post': post
        }
    )

@login_required
def eliminar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.autor != request.user:
        raise PermissionDenied

    if request.method == 'POST':
        post.delete()
        return redirect('lista_posts')

    return render(
        request,
        'posts/eliminar_post.html',
        {'post': post}
    )

