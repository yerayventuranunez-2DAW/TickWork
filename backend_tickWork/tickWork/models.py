from django.db import models
from django.contrib.auth.hashers import check_password, make_password
from django.db import models
from django.utils import timezone


class Empresa(models.Model):

    nombre = models.CharField(max_length=100)
    cif = models.CharField(max_length=20, unique=True)
    correo = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15, blank=True)
    direccion = models.CharField(max_length=200, blank=True)
    fecha_alta = models.DateField(default=timezone.now)

    def __str__(self):
        return self.nombre


class Usuario(models.Model):
    ROLES = [
        ("AD", "Administrador"),
        ("RE", "Responsable"),
        ("TR", "Trabajador"),
    ]

    nombre = models.CharField(max_length=50)
    apellido1 = models.CharField(max_length=100)
    apellido2 = models.CharField(max_length=100)
    correo = models.CharField(max_length=100, unique=True)
    contrasenia = models.CharField(max_length=255)
    rol = models.CharField(max_length=2, choices=ROLES, default="TR")
    activo = models.BooleanField(default=True)
    fecha_alta = models.DateTimeField(default=timezone.now)
    idResponsable = models.ForeignKey(
            "self", on_delete=models.SET_NULL, null=True, blank=True,
            related_name="trabajadores",
        )
    idEmpresa = models.ForeignKey(Empresa, on_delete=models.CASCADE)


    #Guarda la cotraseña como un hash
    def set_password(self, password):
        self.contrasenia = make_password(password)

    def check_password(self, password):
        return check_password(password, self.contrasenia)

    def __str__(self):
        return f"{self.nombre} {self.apellido1} {self.apellido2} ({self.correo})"


class Beacon(models.Model):
    ESTADOS = [
        ("AC", "Activo"),
        ("IN", "Inactivo"),
        ("PE", "Perdido"),
        ("SB", "Sin batería"),
    ]

    identificador = models.CharField(max_length=100, unique=True)
    fecha_asignacion = models.DateField(null=True, blank=True)
    estado = models.CharField(max_length=2, choices=ESTADOS, default="AC")
    activo = models.BooleanField(default=True)
    idUsuario = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)


    def __str__(self):
        return self.identificador


class CentroTrabajo(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200, blank=True)
    idEmpresa = models.ForeignKey(Empresa, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre


class Antena(models.Model):
    NUMEROS = [
        ("1", "Antena 1"),
        ("2", "Antena 2"),
    ]
    nombre = models.CharField(max_length=1, choices=NUMEROS)
    identificador = models.CharField(max_length=100, unique=True)
    activo = models.BooleanField(default=True)
    ultima_conexion = models.DateTimeField(null=True, blank=True)
    idCentro = models.ForeignKey(CentroTrabajo, on_delete=models.CASCADE)


    def __str__(self):
        return f"Antena {self.nombre} - {self.centro}"


class Fichaje(models.Model):
    ESTADOS = [
        ("AB", "Abierto"),
        ("CE", "Cerrado"),
        ("IN", "Incompleto"),
    ]
    ORIGENES = [
        ("AU", "Automático"),
        ("MA", "Manual"),
    ]

    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="fichajes")
    idCentro = models.ForeignKey(CentroTrabajo, on_delete=models.CASCADE)
    fecha_hora_entrada = models.DateTimeField()
    fecha_hora_salida = models.DateTimeField(null=True, blank=True)
    estado = models.CharField(max_length=2, choices=ESTADOS, default="AB")
    origen = models.CharField(max_length=2, choices=ORIGENES, default="AU")
    registrado_por = models.ForeignKey(
        Usuario, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="fichajes_registrados",
    )
    observaciones = models.TextField(blank=True)


class Deteccion(models.Model):
    idBeacon = models.ForeignKey(Beacon, on_delete=models.CASCADE)
    idAntena = models.ForeignKey(Antena, on_delete=models.CASCADE)
    fecha_hora = models.DateTimeField(default=timezone.now)
    intensidad_senal = models.IntegerField(null=True, blank=True)
    procesada = models.BooleanField(default=False)
    descartada = models.BooleanField(default=False)
    idFichaje = models.ForeignKey(Fichaje, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.beacon} - antena {self.antena.nombre} - {self.fecha_hora}"


class Incidencia(models.Model):
    TIPOS = [
        ("CI", "Cruce incompleto"),
        ("SC", "Salida sin cruce"),
        ("DE", "Doble entrada"),
        ("SE", "Salida sin entrada"),
        ("SB", "Beacon sin batería"),
        ("FA", "Fallo de antena"),
        ("FM", "Fichaje manual"),
        ("OT", "Otro"),
    ]
    ESTADOS = [
        ("PE", "Pendiente"),
        ("RV", "En revisión"),
        ("RS", "Resuelta"),
    ]

    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="incidencias")
    idFichaje = models.ForeignKey(Fichaje, on_delete=models.SET_NULL, null=True, blank=True)
    tipo = models.CharField(max_length=2, choices=TIPOS, default="OT")
    descripcion = models.TextField()
    fecha = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=2, choices=ESTADOS, default="PE")
    creada_por = models.ForeignKey(
        Usuario, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="incidencias_creadas",
    )
    responsable = models.ForeignKey(
        Usuario, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="incidencias_gestionadas",
    )
    resolucion = models.TextField(blank=True)
    fecha_resolucion = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Incidencia {self.id} - {self.estado}"


class Notificacion(models.Model):
    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    incidencia = models.ForeignKey(Incidencia, on_delete=models.CASCADE, null=True, blank=True)
    titulo = models.CharField(max_length=150)
    mensaje = models.TextField()
    leida = models.BooleanField(default=False)
    fecha = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.titulo