from django.shortcuts import render, redirect
from .models import Producto, TipoArtesania, Artesana


def lista_productos(request):
    productos = Producto.objects.all()
    context = {'productos': productos}

    return render(request, 'productos/lista_productos.html', context)




def registrar_producto(request):
    tipos = TipoArtesania.objects.all()
    artesanas = Artesana.objects.all()

    if request.method == 'POST':
        tipo_id = request.POST.get('tipo')
        nombre = request.POST.get('nombre')
        diseno = request.POST.get('diseno')
        materiales = request.POST.get('materiales')
        precio = request.POST.get('precio')
        stock = request.POST.get('stock')
        artesana_id = request.POST.get('artesana')

        tipo = TipoArtesania.objects.get(id=tipo_id)
        artesana = Artesana.objects.get(id=artesana_id)

        Producto.objects.create(
            tipo=tipo,
            nombre=nombre,
            diseno=diseno,
            materiales=materiales,
            precio=precio,
            stock=stock,
            artesana=artesana
        )

        return redirect('lista_productos')

    context = {'tipos': tipos, 'artesanas': artesanas}

    return render(request, 'productos/registrar_producto.html', context)
