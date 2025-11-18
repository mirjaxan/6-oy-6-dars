from django import forms

class Movie(forms.Form):
    title = forms.CharField(max_length=100)
    year = forms.IntegerField(min_value=1888, max_value=2100)
    genre = forms.CharField(max_length=100)
    duration = forms.CharField(max_length=100)

    
