from django.shortcuts import render, get_object_or_404, redirect
import pandas as pd
from adminview.models import manualepcinventory
from django.core.files.storage import FileSystemStorage
from .forms import ManualEpcInventoryForm
from django.db.models import Q
import base64
from django.core.files.base import ContentFile




def importar_excel(request):
    mensaje = ''
    if request.method == 'POST' and request.FILES.get('archivo'):
        archivo = request.FILES['archivo']
        fs = FileSystemStorage()
        nombre_archivo = fs.save(archivo.name, archivo)
        ruta_archivo = fs.path(nombre_archivo)

        try:
            df = pd.read_excel(ruta_archivo)

            for _, fila in df.iterrows():
                hostname = fila.get('hostname')
                if not manualepcinventory.objects.filter(hostname=hostname).exists():
                    manualepcinventory.objects.create(
                    hostname=hostname,
                    domainname=fila.get('domainname', ''),
                    user=fila.get('user', ''),
                    os=fila.get('os', ''),
                    
                    computertype=fila.get('computertype', ''),
                    manufacter=fila.get('manufacter', ''),
                    devicemodel=fila.get('devicemodel', ''),
                    serialnumber=fila.get('serialnumber', ''),
                    productid=fila.get('productid', ''),
                    ipaddress=fila.get('ipaddress', ''),
                    
                    
                    
                    
                )

            mensaje = 'Importación exitosa'

        except Exception as e:
            mensaje = f'Error: {str(e)}'

    return render(request, 'import.html', {'mensaje': mensaje})


def registro_manual(request):
    mensaje = ''
    form = ManualEpcInventoryForm()
    resultados = []

    if request.method == 'POST' and 'buscar' in request.POST:
        # Procesar búsqueda
        query = request.POST.get('query', '').strip()
        if query:
            resultados = manualepcinventory.objects.filter(
                Q(hostname__icontains=query) |
                Q(domainname__icontains=query) |
                Q(user__icontains=query) |
                Q(os__icontains=query) |
                Q(computertype__icontains=query) |
                Q(manufacter__icontains=query) |
                Q(devicemodel__icontains=query) |
                Q(serialnumber__icontains=query) |
                Q(osversion__icontains=query) |
                Q(ipaddress__icontains=query) |
                Q(ticket__icontains=query) |
                Q(linkTicket__icontains=query)
            )
            if not resultados:
                mensaje = 'No se encontraron resultados.'

    elif request.method == 'POST' and 'guardar' in request.POST:
        # Guardar nuevo registro
        form = ManualEpcInventoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            mensaje = 'Registro manual guardado exitosamente'
            form = ManualEpcInventoryForm()
        else:
            mensaje = 'Error al enviar el formulario'

    return render(request, 'insertdata.html', {
        'form': form,
        'mensaje': mensaje,
        'resultados': resultados
    })


def editar_equipo(request, id):
    equipo = get_object_or_404(manualepcinventory, id=id)
    mensaje = ''

    if request.method == 'POST':
        form = ManualEpcInventoryForm(request.POST, request.FILES, instance=equipo)
        firma_base64 = request.POST.get('firma_base64', '')

        if form.is_valid():
            equipo = form.save(commit=False)

            # Si hay firma en base64, la convertimos y guardamos
            if firma_base64:
                formato, imgstr = firma_base64.split(';base64,')
                ext = formato.split('/')[-1]  # png, jpg, etc.
                archivo = ContentFile(base64.b64decode(imgstr), name=f"firma_{equipo.id}.{ext}")
                equipo.firma = archivo

            equipo.save()
            mensaje = 'Registro actualizado exitosamente'
            return redirect('registro_manual')

        else:
            mensaje = 'Error al actualizar el registro'
    else:
        form = ManualEpcInventoryForm(instance=equipo)

    return render(request, 'editar.html', {'form': form, 'mensaje': mensaje, 'equipo': equipo})
