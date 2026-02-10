from django import forms
from .models import Movie
from datetime import date

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'poster', 'year']

    # Валидация года выпуска
    def clean_year(self):
        year = self.cleaned_data.get('year')
        current_year = date.today().year
        
        if year < 1895:
            raise forms.ValidationError("Кино тогда еще не изобрели!")
        if year > current_year + 5:
            raise forms.ValidationError("Фильм из будущего? Слишком рано для анонса.")
        return year
