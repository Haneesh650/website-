from django.shortcuts import render,redirect
from .forms import *
from .models import *

# Create your views here.

def book_data(request):
    books_save = BOOKs.objects.all()
    form = BOOKFORM()
    if request.method == 'POST':
        data1 = BOOKFORM(request.POST)
        if data1.is_valid():
            data1.save()
            return redirect("book_data")
    return render(request, 'gt.html', {'form': form, 'books': books_save})

def book_edit(request,id):
    books_edit = BOOKs.objects.get(id=id)
    form = BOOKFORM(instance= books_edit)
    if request.method == 'POST':
        data1 = BOOKFORM(request.POST,instance=books_edit)
        if data1.is_valid():
            data1.save()
        return redirect('book_data')
    return render (request,'gt.html',{'form':form, 'book':books_edit})

def book_Delete(request,id):
    data = BOOKs.objects.get(id=id)
    data.delete()
    return redirect("book_data")



#student model 
# def stud_data(request):
#     stud_save = Student.objects.all()
#     form = StudFORM ()
#     if request.method == 'POST':
#         data= BOOKFORM(request.POST)
#         if data.is_valid():
#             data.save()
#             return redirect('stud_data')
        
#         return render(request,'stud.html',{'form':form,'stud':stud_save})


def course_name(request):
    course_data = course.objects.all()
    form = CourseFORM() 
    if request.method == 'POST':
        data1 = CourseFORM(request.POST)
        if data1.is_valid():
            data1.save()
            return redirect('course_data')
    return render(request, 'course.html', {'form': form, 'course_data': course_data})

def course_edit(request,id):
    course_data = course.objects.get(id=id)
    form = CourseFORM(instance=course_data)
    if request.method == 'POST':
        data1 = CourseFORM( request.POST,instance=course_data)
        if data1.is_valid():
            data1.save()
            return redirect('course_name')
    return render(request,'course.html',{'form':form,'cours':course_data})
    
def course_delete(request,id):
    data = course.objects.get(id=id)
    data.delete()
    return render('course_name')

    


    
     