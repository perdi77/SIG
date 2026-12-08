from django.contrib import admin
from .models import Provinsi, Kabkota


@admin.register(Provinsi)
class ProvinsiAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name', 'latitude', 'longitude')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)


@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province')
    search_fields = ('id', 'name', 'alt_name', 'province__name')
    list_filter = ('province',)
    ordering = ('id',)
