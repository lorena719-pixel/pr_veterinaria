from datetime import date
from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Cita

MASCOTAS = [
    {'nombre': 'Luna', 'tipo': 'Perro', 'edad': '2 años', 'raza': 'Mestiza', 'foto': 'https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=900&q=85', 'texto': 'Cariñosa y tranquila; disfruta los paseos y las siestas al sol.'},
    {'nombre': 'Milo', 'tipo': 'Gato', 'edad': '8 meses', 'raza': 'Atigrado', 'foto': 'https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=900&q=85', 'texto': 'Curioso y juguetón. Siempre está listo para explorar.'},
    {'nombre': 'Toby', 'tipo': 'Perro', 'edad': '4 años', 'raza': 'Beagle', 'foto': 'https://images.unsplash.com/photo-1505628346881-b72b27e84530?auto=format&fit=crop&w=900&q=85', 'texto': 'Sociable, noble y experto en hacer nuevos amigos.'},
    {'nombre': 'Nala', 'tipo': 'Gata', 'edad': '1 año', 'raza': 'Carey', 'foto': 'https://images.unsplash.com/photo-1573865526739-10659fec78a5?auto=format&fit=crop&w=900&q=85', 'texto': 'Dulce compañera que adora los lugares cómodos y las caricias.'},
    {'nombre': 'Bruno', 'tipo': 'Perro', 'edad': '3 años', 'raza': 'Labrador mestizo', 'foto': 'https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=900&q=85', 'texto': 'Activo y leal; el compañero ideal para una familia aventurera.'},
    {'nombre': 'Pipa', 'tipo': 'Gata', 'edad': '6 meses', 'raza': 'Blanca y negra', 'foto': 'https://images.unsplash.com/photo-1511044568932-338cba0ad803?auto=format&fit=crop&w=900&q=85', 'texto': 'Pequeña, valiente y muy consentida. Busca un hogar para siempre.'},
]

def adopcion(request):
    return render(request, 'mascotas/adopcion.html', {'mascotas': MASCOTAS})

def citas(request):
    if request.method == 'POST':
        mascota = request.POST.get('mascota', '').strip()
        servicio = request.POST.get('servicio', '')
        fecha = request.POST.get('fecha', '')
        hora = request.POST.get('hora', '')
        if not all((mascota, servicio, fecha, hora)):
            messages.error(request, 'Completa todos los datos para solicitar la cita.')
        elif fecha < date.today().isoformat():
            messages.error(request, 'Selecciona una fecha de hoy en adelante.')
        else:
            Cita.objects.create(mascota=mascota, servicio=servicio, fecha=fecha, hora=hora)
            messages.success(request, f'Solicitud recibida para {mascota}. Te contactaremos para confirmar.')
            return redirect('mascotas:citas')
    return render(request, 'mascotas/citas.html', {'hoy': date.today().isoformat()})
