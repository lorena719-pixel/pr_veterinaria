from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(
        name='Cita',
        fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('mascota', models.CharField(max_length=100)),
            ('servicio', models.CharField(choices=[('consulta', 'Consulta general'), ('vacunacion', 'Vacunación'), ('urgencia', 'Urgencia'), ('control', 'Control preventivo')], max_length=20)),
            ('fecha', models.DateField()),
            ('hora', models.TimeField()),
            ('creada', models.DateTimeField(auto_now_add=True)),
        ],
    )]
