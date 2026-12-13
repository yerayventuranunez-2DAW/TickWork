import re
from datetime import date

from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from .models import Empresa, Beacon


class EmpresaForm(forms.ModelForm):
    class Meta:
        model = Empresa
        fields = [
            'nombre',
            'cif',
            'correo',
            'telefono',
            'direccion',
            'fecha_alta',
        ]
        labels = {
            'nombre': 'Nombre de la Empresa',
            'cif': 'CIF',
            'correo': 'Correo Electrónico',
            'telefono': 'Teléfono',
            'direccion': 'Dirección',
            'fecha_alta': 'Fecha de alta',
        }
        widgets = {
            'fecha_alta': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
        }

    def clean(self):
        print("CLEAN EJECUTADO")
        super().clean()
        nombre = self.cleaned_data.get('nombre')
        cif = self.cleaned_data.get('cif')
        correo = self.cleaned_data.get('correo')
        telefono = self.cleaned_data.get('telefono')
        direccion = self.cleaned_data.get('direccion')
        fecha_alta = self.cleaned_data.get('fecha_alta')

        # 1. Nombre: mínimo 2 caracteres (sin contar espacios sobrantes)
        if nombre and len(nombre.strip()) < 2:
            self.add_error('nombre', 'El nombre debe tener al menos 2 caracteres')

        # 2. CIF: formato válido (letra + 7 dígitos + control)
        if cif:
            cif = cif.strip().upper()
            if not re.match(r'^[ABCDEFGHJNPQRSUVW]\d{7}[0-9A-J]$', cif):
                self.add_error('cif', 'El CIF no tiene un formato válido')
            else:
                # 3. Comprobamos que no exista otra empresa con ese CIF
                otra_empresa = Empresa.objects.filter(cif=cif).first()
                if (not (otra_empresa is None
                         or (not self.instance is None and otra_empresa.pk == self.instance.pk))):
                    self.add_error('cif', 'Ya existe una empresa con ese CIF')

        # 4. Correo: formato de email válido
        if correo:
            try:
                validate_email(correo.strip())
            except ValidationError:
                self.add_error('correo', 'Introduce un correo electrónico válido')
        
        if telefono and not re.match(r'^(\+34)?[6789]\d{8}$', telefono.replace(' ', '')):
            self.add_error('telefono', 'Introduce un teléfono español válido')
        
        # 5. Fecha de alta: no puede ser futura
        if fecha_alta and fecha_alta > date.today():
            self.add_error('fecha_alta', 'La fecha de alta no puede ser futura')

        # 6. Al menos un dato de contacto: teléfono o dirección
        if not telefono and not direccion:
            self.add_error('telefono', 'Indica al menos un teléfono o una dirección')
            self.add_error('direccion', 'Indica al menos un teléfono o una dirección')

        return self.cleaned_data


class BeaconForm(forms.ModelForm):
    class Meta:
        model = Beacon
        fields = [
            'identificador',
            'fecha_asignacion',
            'estado',
            'activo',
            'idUsuario',
        ]
        labels = {
            'identificador': 'Identificador',
            'fecha_asignacion': 'Fecha de asignación',
            'estado': 'Estado',
            'activo': 'Activo',
            'idUsuario': 'Usuario asignado',
        }
        widgets = {
            'fecha_asignacion': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
        }
 
    def clean(self):
        super().clean()
        identificador = self.cleaned_data.get('identificador')
        fecha_asignacion = self.cleaned_data.get('fecha_asignacion')
        estado = self.cleaned_data.get('estado')
        activo = self.cleaned_data.get('activo')
        usuario = self.cleaned_data.get('idUsuario')
 
        # 1. Identificador: mínimo 3 caracteres (sin contar espacios sobrantes)
        if identificador and len(identificador.strip()) < 3:
            self.add_error('identificador', 'El identificador debe tener al menos 3 caracteres')
 
        # 2. Comprobamos que no exista otro beacon con ese identificador
        if identificador:
            otro_beacon = Beacon.objects.filter(identificador=identificador.strip()).first()
            if (not (otro_beacon is None
                     or (not self.instance is None and otro_beacon.pk == self.instance.pk))):
                self.add_error('identificador', 'Ya existe un beacon con ese identificador')
 
        # 3. Fecha de asignación: no puede ser futura
        if fecha_asignacion and fecha_asignacion > date.today():
            self.add_error('fecha_asignacion', 'La fecha de asignación no puede ser futura')
 
        # 4. Usuario y fecha de asignación deben ir juntos
        if usuario and not fecha_asignacion:
            self.add_error('fecha_asignacion', 'Indica la fecha de asignación del usuario')
        if fecha_asignacion and not usuario:
            self.add_error('idUsuario', 'Indica el usuario al que se asigna el beacon')
 
        # 5. Coherencia entre estado y activo (solo está activo si su estado es "Activo")
        if estado and (estado == 'AC') != activo:
            self.add_error('activo', 'Debe estar marcado como activo solo si el estado es "Activo"')
 
        return self.cleaned_data
 