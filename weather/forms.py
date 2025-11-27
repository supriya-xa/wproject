from django.forms import ModelForm
from .models import WeatherPost

class WeatherPostForm(ModelForm):
    class Meta:
        model = WeatherPost
        fields = ['category', 'title', 'comment', 'image1', 'image2']

