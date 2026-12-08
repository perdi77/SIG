import json
from django.db.models import Count
from django.shortcuts import render
from django.http import HttpResponse
from .models import Provinsi, Kabkota

def petasatu(request):
    return render(request, 'petaindonesia/petasatu.html')

def petadua(request):
    return render(request, 'petaindonesia/petadua.html')

def peta_provinsi(request):
    return render(request, 'petaindonesia/peta_provinsi.html')

def peta_wilayah(request):
    provinsi_qs = Provinsi.objects.annotate(
        jumlah_kabkota=Count('kabkota')
    ).order_by('id')

    kabkota_qs = Kabkota.objects.select_related('province').order_by('id')

    provinsi_data = [
        {
            'id': p.id,
            'name': p.name,
            'alt_name': p.alt_name,
            'latitude': p.latitude,
            'longitude': p.longitude,
            'jumlah_kabkota': p.jumlah_kabkota,
        }
        for p in provinsi_qs
    ]

    kabkota_data = [
        {
            'id': k.id,
            'province_id': k.province_id,
            'province_name': k.province.name,
            'name': k.name,
            'alt_name': k.alt_name,
            'latitude': k.latitude,
            'longitude': k.longitude,
        }
        for k in kabkota_qs
    ]

    context = {
        'total_provinsi': len(provinsi_data),
        'total_kabkota': len(kabkota_data),
        'provinsi_json': json.dumps(provinsi_data),
        'kabkota_json': json.dumps(kabkota_data),
    }
    return render(request, 'petaindonesia/peta_wilayah.html', context)

def peta01(request):
    return render(request, 'petaindonesia/peta01.html')

def peta02(request):
    return render(request, 'petaindonesia/peta02.html')

def peta_kampus(request):
    return render(request, 'petaindonesia/peta_kampus.html')

def petani_jawa(request):
    return render(request, 'petaindonesia/petani_jawa.html')
