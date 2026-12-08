from django.urls import path
from . import views
from . import view_peta

urlpatterns = [
    path('', views.petasatu, name='home'),
    path('welcome/', views.welcome, name='welcome'),
    path('petasatu/', views.petasatu, name='petasatu'),
    path('petadua/', views.petadua, name='petadua'),
    path('peta01/', view_peta.peta01, name='peta01'),
    path('peta01.html', view_peta.peta01, name='peta01_html'),
    path('peta02/', view_peta.peta02, name='peta02'),
    path('peta02.html', view_peta.peta02, name='peta02_html'),
    path('peta_kampus/', view_peta.peta_kampus, name='peta_kampus'),
    path('peta_kampus.html', view_peta.peta_kampus, name='peta_kampus_html'),
    path('peta_provinsi/', view_peta.peta_provinsi, name='peta_provinsi'),
    path('peta_provinsi.html', view_peta.peta_provinsi, name='peta_provinsi_html'),
    path('peta_wilayah/', view_peta.peta_wilayah, name='peta_wilayah'),
    path('peta_wilayah.html', view_peta.peta_wilayah, name='peta_wilayah_html'),
    path('petani_jawa/', view_peta.petani_jawa, name='petani_jawa'),
    path('petani_jawa.html', view_peta.petani_jawa, name='petani_jawa_html'),
]
