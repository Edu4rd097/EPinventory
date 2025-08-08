from django.shortcuts import render, get_object_or_404
from adminview.models import manualepcinventory
from django.db.models import Q

def viewtable(request):
    datos = manualepcinventory.objects.filter(
        Q(hostname__icontains='LAPOM') |
        Q(hostname__icontains='COE') |
        Q(hostname__icontains='ZIM')
    )
    
    return render(request, 'endpoints.html', {'datos': datos})

def reports(request,id):

    report = get_object_or_404(manualepcinventory, pk=id)
    historial = report.history.all().order_by('-history_date')  

    return render(request, 'reports.html', {
        'report': report,
        'historial': historial
    })