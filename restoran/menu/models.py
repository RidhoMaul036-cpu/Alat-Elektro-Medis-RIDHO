from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime

class AlatElektromedis(models.Model):
    KONDISI_CHOICES = [
        ('Baik', 'Baik'),
        ('Perlu Perawatan', 'Perlu Perawatan'),
        ('Rusak', 'Rusak'),
    ]

    kode_alat = models.CharField(max_length=20, unique=True)
    nama_alat = models.CharField(max_length=100)
    jenis_alat = models.CharField(max_length=100)
    lokasi = models.CharField(max_length=100)
    tahun_pengadaan = models.IntegerField()
    kondisi = models.CharField(max_length=30, choices=KONDISI_CHOICES)
    status_kelayakan = models.CharField(max_length=50, editable=False) # Otomatis diisi oleh sistem

    def save(self, *args, **kwargs):
        # 1. Algoritma Validasi Bawaan Python (Ketentuan C)
        if not self.kode_alat:
            raise ValidationError("Kode alat tidak boleh kosong.")
        if not self.nama_alat:
            raise ValidationError("Nama alat tidak boleh kosong.")
        try:
            tahun = int(self.tahun_pengadaan)
        except ValueError:
            raise ValidationError("Tahun pengadaan harus berupa angka.")
        
        tahun_sekarang = datetime.now().year
        if self.tahun_pengadaan > tahun_sekarang:
            raise ValidationError("Tahun pengadaan tidak boleh melebihi tahun berjalan.")

        # 2. Algoritma Percabangan Status Kelayakan (Ketentuan C.1)
        if self.kondisi == "Baik":
            self.status_kelayakan = "Layak Digunakan"
        elif self.kondisi == "Perlu Perawatan":
            self.status_kelayakan = "Layak dengan Catatan"
        else:
            self.status_kelayakan = "Tidak Layak Digunakan"
            
        super(AlatElektromedis, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.kode_alat} - {self.nama_alat}"