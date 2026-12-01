from django.test import TestCase, Client
from django.urls import reverse

class PetaIndonesiaTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_welcome_view(self):
        response = self.client.get('/welcome/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Selamat Datang")

    def test_petasatu_view(self):
        response = self.client.get('/petasatu/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'petaindonesia/petasatu.html')
        self.assertContains(response, "Peta Indonesia")

    def test_petadua_view(self):
        response = self.client.get('/petadua/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'petaindonesia/petadua.html')
        self.assertContains(response, "Peta Jabodetabek")

    def test_peta_provinsi_view(self):
        response = self.client.get('/petaindonesia/peta_provinsi/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'petaindonesia/peta_provinsi.html')
        self.assertContains(response, "Peta Provinsi Indonesia")
        self.assertContains(response, "provinces.json")

    def test_peta_provinsi_short_url(self):
        response = self.client.get('/peta_provinsi/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'petaindonesia/peta_provinsi.html')

    def test_peta_kampus_view(self):
        response = self.client.get('/peta_kampus/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'petaindonesia/peta_kampus.html')
        self.assertContains(response, "STT Terpadu Nurul Fikri")

    def test_petani_jawa_view(self):
        response = self.client.get('/petaindonesia/petani_jawa/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'petaindonesia/petani_jawa.html')
        self.assertContains(response, "Peta Sebaran Petani")

    def test_static_provinces_json(self):
        from django.contrib.staticfiles import finders
        self.assertIsNotNone(finders.find('json/provinces.json'))
        self.assertIsNotNone(finders.find('json/petani_jawa.json'))
        for code in ['31', '32', '33', '34', '35', '36']:
            self.assertIsNotNone(finders.find(f'json/{code}.geojson'))
