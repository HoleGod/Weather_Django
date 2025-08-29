from django import forms
from .models import Weather

class AddWeatherAdmin(forms.ModelForm):
    class Meta:
        model = Weather
        fields = ('city',)
        
class AddForm(forms.ModelForm):
    city = forms.CharField(max_length=20, 
                           required=False, 
                           label='cities',
                           widget = forms.TextInput(attrs={
                                    'class': 'form-control',
                                    'placeholder': 'Enter city...',
                                    'list': 'cities-list',
                                    'autocomplete': 'off'
                                })
                            )
    class Meta:
        model = Weather
        fields = ('city',)