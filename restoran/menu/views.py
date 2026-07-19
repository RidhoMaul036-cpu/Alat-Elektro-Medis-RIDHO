from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import AlatElektromedis
from .forms import AlatElektromedisForm

# READ & SEARCH & LOOP COUNT
def index(request):
    query = request.GET.get('q', '')
    
    # 1. Algoritma Pencarian (Ketentuan C.3)
    if query:
        daftar_alat = AlatElektromedis.objects.filter(
            Q(nama_alat__icontains=query) | Q(kode_alat__icontains=query)
        )
    else:
        daftar_alat = AlatElektromedis.objects.all()

    # 2. Algoritma Perulangan Manual menghitung kondisi (Ketentuan C.2)
    jumlah_baik = 0
    jumlah_perawatan = 0
    jumlah_rusak = 0
    
    for alat in daftar_alat:
        if alat.kondisi == "Baik":
            jumlah_baik += 1
        elif alat.kondisi == "Perlu Perawatan":
            jumlah_perawatan += 1
        elif alat.kondisi == "Rusak":
            jumlah_rusak += 1

    context = {
        'data': daftar_alat,
        'query': query,
        'jumlah_baik': jumlah_baik,
        'jumlah_perawatan': jumlah_perawatan,
        'jumlah_rusak': jumlah_rusak,
    }
    return render(request, 'menu/index.html', context)

# CREATE
def create(request):
    error_msg = None
    if request.method == 'POST':
        form = AlatElektromedisForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('index')
            except Exception as e:
                error_msg = str(e).replace("['", "").replace("']", "")
    else:
        form = AlatElektromedisForm()
    return render(request, 'menu/create.html', {'form': form, 'error_msg': error_msg})

# UPDATE
def update(request, id):
    alat = get_object_or_404(AlatElektromedis, id=id)
    if request.method == 'POST':
        form = AlatElektromedisForm(request.POST, instance=alat)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AlatElektromedisForm(instance=alat)
    return render(request, 'menu/update.html', {'form': form, 'alat': alat})

# DELETE
def delete(request, id):
    alat = get_object_or_404(AlatElektromedis, id=id)
    if request.method == 'POST':
        alat.delete()
        return redirect('index')
    return render(request, 'menu/delete.html', {'alat': alat})

# DETAIL
def detail(request, id):
    alat = get_object_or_404(AlatElektromedis, id=id)
    return render(request, 'menu/detail.html', {'alat': alat})