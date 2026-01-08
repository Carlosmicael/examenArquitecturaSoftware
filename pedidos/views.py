
# Create your views here.
from django.shortcuts import render, redirect
from .models import Cliente, Pedido, DetallePedido
from productos.models import Producto


def registrar_pedido(request):
    productos = Producto.objects.all()

    if request.method == 'POST':
        nombre_cliente = request.POST.get('cliente')
        tipo_cliente = request.POST.get('tipo_cliente')
        forma_pago = request.POST.get('forma_pago')

        cliente = Cliente.objects.create(
            nombre=nombre_cliente,
            tipo=tipo_cliente
        )

        pedido = Pedido.objects.create(
            cliente=cliente,
            estado='pendiente',
            forma_pago=forma_pago
        )

        total = 0

        for producto in productos:
            cantidad = request.POST.get(f'cantidad_{producto.id}')

            if cantidad and int(cantidad) > 0:
                cantidad = int(cantidad)
                subtotal = cantidad * producto.precio
                total += subtotal

                DetallePedido.objects.create(
                    pedido=pedido,
                    producto=producto,
                    cantidad=cantidad,
                    precio_unitario=producto.precio
                )

                producto.stock -= cantidad
                producto.save()

        pedido.total = total
        pedido.save()

        return redirect('lista_pedidos')

    context = {'productos': productos}

    return render(request, 'pedidos/registrar_pedido.html', context)




def lista_pedidos(request):
    pedidos = Pedido.objects.all().order_by('-fecha')

    context = {'pedidos': pedidos}

    return render(request, 'pedidos/lista_pedidos.html', context)


def home(request):
    return redirect('lista_pedidos')