from django.contrib import admin
from .models import Empresa, Usuario,Beacon, CentroTrabajo, Antena, Fichaje, Deteccion, Incidencia, Notificacion

admin.site.register(Empresa)
admin.site.register(Usuario)
admin.site.register(Beacon)
admin.site.register(CentroTrabajo)
admin.site.register(Antena)
admin.site.register(Fichaje)
admin.site.register(Deteccion)
admin.site.register(Incidencia)
admin.site.register(Notificacion)