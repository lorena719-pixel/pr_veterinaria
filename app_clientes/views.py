from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Cliente

VETERINARIOS = [
    {'nombre': 'Dra. Valentina Ríos', 'especialidad': 'Medicina de perros y gatos', 'horario': 'Lun–Vie · 8:00 a. m.–5:00 p. m.', 'foto': 'https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=800&q=85', 'inicial': 'VR'},
    {'nombre': 'Dr. Mateo Salazar', 'especialidad': 'Animales exóticos', 'horario': 'Mar–Sáb · 9:00 a. m.–6:00 p. m.', 'foto': 'https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=800&q=85', 'inicial': 'MS'},
    {'nombre': 'Dra. Camila Torres', 'especialidad': 'Cirugía y urgencias', 'horario': 'Lun–Sáb · 7:00 a. m.–4:00 p. m.', 'foto': 'https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=800&q=85', 'inicial': 'CT'},
]

def registro(request):
    if request.method == 'POST':
        form = {campo: request.POST.get(campo, '').strip() for campo in ('nombre', 'telefono', 'correo', 'direccion')}
        if not all(form.values()):
            messages.error(request, 'Completa todos los campos para continuar.')
        elif not request.POST.get('consentimiento'):
            messages.error(request, 'Necesitamos tu consentimiento para tratar los datos.')
        elif Cliente.objects.filter(correo=form['correo']).exists():
            messages.error(request, 'Ya existe un registro con ese correo electrónico.')
        else:
            Cliente.objects.create(**form)
            messages.success(request, '¡Registro recibido! Nuestro equipo te dará la bienvenida pronto.')
            return redirect('clientes:registro')
    return render(request, 'clientes/registro.html')

def veterinarios(request):
    return render(request, 'clientes/veterinarios.html', {'veterinarios': VETERINARIOS})
