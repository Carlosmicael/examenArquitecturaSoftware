# Create your views here.

from django.shortcuts import render, redirect
from .models import Feria, Evento, ProductoDestacado
from productos.models import Producto


def registrar_feria(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        lugar = request.POST.get('lugar')
        fecha_inicio = request.POST.get('fecha_inicio')
        fecha_fin = request.POST.get('fecha_fin')

        Feria.objects.create(nombre=nombre, lugar=lugar, fecha_inicio=fecha_inicio, fecha_fin=fecha_fin)

        return redirect('menu_promociones')

    return render(request, 'promociones/registrar_feria.html')


def registrar_evento(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        fecha = request.POST.get('fecha')

        Evento.objects.create(nombre=nombre, descripcion=descripcion, fecha=fecha)

        return redirect('menu_promociones')

    return render(request, 'promociones/registrar_evento.html')



def registrar_producto_destacado(request):
    productos = Producto.objects.all()
    ferias = Feria.objects.all()
    eventos = Evento.objects.all()

    if request.method == 'POST':
        producto_id = request.POST.get('producto')
        feria_id = request.POST.get('feria')
        evento_id = request.POST.get('evento')

        producto = Producto.objects.get(id=producto_id)
        feria = Feria.objects.get(id=feria_id) if feria_id else None
        evento = Evento.objects.get(id=evento_id) if evento_id else None

        ProductoDestacado.objects.create(producto=producto, feria=feria, evento=evento)

        return redirect('menu_promociones')

    context = {'productos': productos, 'ferias': ferias, 'eventos': eventos}

    return render(request, 'promociones/registrar_producto_destacado.html', context)


def menu_promociones(request):
    return render(request, 'promociones/menu_promociones.html')
