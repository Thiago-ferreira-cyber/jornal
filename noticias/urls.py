from django.urls import path
from . import views

app_name = 'noticias'

urlpatterns = [
    path('', views.lista_artigos, name='lista_artigos'),
    path('artigo/<int:artigo_id>/', views.artigo_detalhe, name='artigo_detalhe'),
    path('artigo/<int:artigo_id>/comentarios/', views.comentarios, name='comentarios'),
]