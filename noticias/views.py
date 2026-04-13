from django.shortcuts import render, get_object_or_404, redirect
from .models import Artigo, Comentario
from .forms import ComentarioForm

def lista_artigos(request):
    artigos = Artigo.objects.all().order_by('-data_publicacao')
    return render(request, 'noticias/lista_artigos.html', {'artigos': artigos})

def artigo_detalhe(request, artigo_id):
    artigo = get_object_or_404(Artigo, id=artigo_id)
    return render(request, 'noticias/artigo_detalhe.html', {'artigo': artigo})

def comentarios(request, artigo_id):
    artigo = get_object_or_404(Artigo, id=artigo_id)
    comentarios = artigo.comentarios.all().order_by('-data_criacao')
    
    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.artigo = artigo
            comentario.save()
            return redirect('comentarios', artigo_id=artigo.id)
    else:
        form = ComentarioForm()
    
    return render(request, 'noticias/comentarios.html', {
        'artigo': artigo,
        'comentarios': comentarios,
        'form': form
    })

# Create your views here.
