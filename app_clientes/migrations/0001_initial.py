from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(
        name='Cliente',
        fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('nombre', models.CharField(max_length=120)),
            ('telefono', models.CharField(max_length=30)),
            ('correo', models.EmailField(max_length=254, unique=True)),
            ('direccion', models.CharField(max_length=220)),
            ('creado', models.DateTimeField(auto_now_add=True)),
        ],
    )]
