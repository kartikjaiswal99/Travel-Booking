from django import forms
from .models import Booking, TravelOption

class BookingForm(forms.ModelForm):
    passenger_names = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 3, 
            'placeholder': 'Enter passenger names (one per line)',
            'class': 'form-control'
        }),
        help_text='Enter one passenger name per line'
    )
    
    class Meta:
        model = Booking
        fields = ['number_of_seats', 'passenger_names']
        widgets = {
            'number_of_seats': forms.NumberInput(attrs={'min': 1, 'max': 10, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        self.travel_option = kwargs.pop('travel_option', None)
        super().__init__(*args, **kwargs)
        
        if self.travel_option:
            self.fields['number_of_seats'].widget.attrs['max'] = self.travel_option.available_seats
    
    def clean_number_of_seats(self):
        number_of_seats = self.cleaned_data['number_of_seats']
        if self.travel_option and number_of_seats > self.travel_option.available_seats:
            raise forms.ValidationError(f'Only {self.travel_option.available_seats} seats available.')
        return number_of_seats
    
    def clean_passenger_names(self):
        passenger_names = self.cleaned_data['passenger_names']
        names = [name.strip() for name in passenger_names.split('\n') if name.strip()]
        number_of_seats = self.cleaned_data.get('number_of_seats', 0)
        
        if len(names) != number_of_seats:
            raise forms.ValidationError(f'Please provide exactly {number_of_seats} passenger names.')
        
        return names

class TravelSearchForm(forms.Form):
    TRAVEL_TYPES = [
        ('', 'All Types'),
        ('flight', 'Flight'),
        ('train', 'Train'),
        ('bus', 'Bus'),
    ]
    
    source = forms.CharField(max_length=100, required=False)
    destination = forms.CharField(max_length=100, required=False)
    travel_type = forms.ChoiceField(choices=TRAVEL_TYPES, required=False)
    departure_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
