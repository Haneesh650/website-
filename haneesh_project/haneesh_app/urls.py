from django.urls import path
from .views import * 

urlpatterns = [
    path('books/',book_data,name="book_data"),
    path('edit/<int:id>/',book_edit,name ="book_edit"),
    path('delete/<int:id>/',book_Delete,name ="book_delete"),

    # path('stud/',stud_data,name="stud_data"),


    path('course/',course_name,name="course_data"),
    path('course/edit/<int:id>/',course_edit,name="course_edit"),
    path('course/delete/<int:id>/',course_delete,name="course_delete")

  
]