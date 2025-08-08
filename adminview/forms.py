from django import forms


from .models import manualepcinventory

class ManualEpcInventoryForm(forms.ModelForm):
    class Meta:
        model = manualepcinventory
        fields = [
            'hostname',
            'user',
            'computertype',
            'manufacter',
            'devicemodel',
            'serialnumber',
            'ticket',
            'linkTicket',
            'responsiva',
            'imgequipo',
            'imgequipo2',
        ]
        