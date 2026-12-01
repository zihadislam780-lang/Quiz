from django import forms
from .models import *

class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['name','student_class','age','gender','institution']