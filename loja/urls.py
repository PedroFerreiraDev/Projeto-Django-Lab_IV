from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('produtos/', views.listar_produtos, name='produtos'),
    path('criar/', views.criar_produto, name='criar'),
    path('editar/<int:id>/', views.editar_produto, name='editar'),
    path('deletar/<int:id>/', views.deletar_produto, name='deletar'),
    path('produto/<int:id>/', views.detalhe_produto, name='detalhe'),
    path('contato/', views.contato, name='contato'),
]