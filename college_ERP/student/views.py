from django.shortcuts import render
from .models import Student
# Create your views here.
#content = {'Name':"Ayush",'RegNo':'24E111A78','Age':19}
#student_list=["Ayush","Aman","Rajesh","Nishant"]
marks=39
def student(request):
    student =Student.objects.all()
    content={'student':student}
    return render(request,'student/student.html',content)
