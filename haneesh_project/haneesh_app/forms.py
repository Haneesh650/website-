from django import forms 
from .models import *

class BOOKFORM(forms.ModelForm):
    class Meta:
        model = BOOKs
        fields = "__all__"

# class StudFORM(forms.ModelForm):
#     class Meta:
#         model = Student
#         fields = "__all__"


class CourseFORM(forms.ModelForm):
    class Meta:
        model = course
        fields = "__all__" 


        