from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .forms import EmpresaForm, BeaconForm
from .models import Empresa, Beacon


def index(request):
    return render(request, 'index.html')


def lista_empresas(request):
    empresas = Empresa.objects.all().order_by('nombre')
    return render(request, 'lista_empresas.html', {'empresas': empresas})

def crear_empresa(request):
    if request.method == 'POST':
        formulario = EmpresaForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Empresa creada correctamente')
            return redirect('index')
    else:
        formulario = EmpresaForm()
    return render(request, 'crear_empresa.html', {'formulario': formulario})


def editar_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, pk=empresa_id)
    if request.method == 'POST':
        formulario = EmpresaForm(request.POST, instance=empresa)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Empresa actualizada correctamente')
            return redirect('index')
    else:
        formulario = EmpresaForm(instance=empresa)
    return render(request, 'editar_empresa.html', {
        'formulario': formulario,
        'empresa': empresa,
    })

def eliminar_empresa(request, empresa_id=None):
    if empresa_id is not None:
        empresa = get_object_or_404(Empresa, id=empresa_id)
        empresa.delete()
    empresas = Empresa.objects.all().order_by('nombre')
    return render(request, 'eliminar_empresa.html', {'empresas': empresas})


def lista_beacons(request):
    beacons = Beacon.objects.all().order_by('identificador')
    return render(request, 'lista_beacons.html', {'beacons': beacons})


def crear_beacon(request):
    if request.method == 'POST':
        formulario = BeaconForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('index')
    else:
        formulario = BeaconForm()
    return render(request, 'crear_beacon.html', {'formulario': formulario})


def editar_beacon(request, beacon_id):
    beacon = get_object_or_404(Beacon, pk=beacon_id)
    if request.method == 'POST':
        formulario = BeaconForm(request.POST, instance=beacon)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Beacon actualizado correctamente')
            return redirect('lista_beacons')
    else:

        formulario = BeaconForm(instance=beacon, initial={'idUsuario': beacon.idUsuario_id})    
    return render(request, 'editar_beacon.html', {
        'formulario': formulario,
        'beacon': beacon,
    })


def eliminar_beacon(request, beacon_id=None):
    if beacon_id is not None:
        beacon = get_object_or_404(Beacon, id=beacon_id)
        beacon.delete()
    beacons = Beacon.objects.all().order_by('identificador')
    return render(request, 'eliminar_beacon.html', {'beacons': beacons})