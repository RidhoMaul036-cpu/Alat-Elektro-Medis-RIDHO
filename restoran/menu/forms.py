from django import forms
from .models import AlatElektromedis

class AlatElektromedisForm(forms.ModelForm):
    class Meta:
        model = AlatElektromedis
        fields = ['kode_alat', 'nama_alat', 'jenis_alat', 'lokasi', 'tahun_pengadaan', 'kondisi']