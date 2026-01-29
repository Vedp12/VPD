from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import datetime
from django.http import HttpResponse
from .models import *  

def nav(request):
   return render(request, 'navbar.html')

def front(request):
    if request.method == "POST":
        front_name = request.POST.get("front_name")
        front_email = request.POST.get("front_email")
        Fronts.objects.all().delete()  
        Fronts.objects.create(
            front_name=front_name,
            front_email=front_email
        )
        return redirect('home')
    latest_front = Fronts.objects.last()
    return render(request, 'front.html', {'latest_front': latest_front})

def home(request):
    latest_front = Fronts.objects.last()
    notes_list = Notes.objects.all()
    home_dirc = {'current_page': 'home', 'latest_front': latest_front,'notes_list':notes_list}
    return render(request, 'home.html', home_dirc)
 
def work(request):
    return render(request, 'work.html', {'current_page': 'work'})


def work_todo(request):
    if request.method == "POST":
        Task_Name = request.POST.get("Task_Name")
        Task_Priority = request.POST.get("Task_Priority")
        Task_Date = request.POST.get("Task_Date")
        Task_Folder = request.POST.get("Task_Folder")

        try:
            naive_datetime = datetime.strptime(Task_Date, '%Y-%m-%dT%H:%M')
            aware_datetime = timezone.make_aware(naive_datetime)
            Tasks_Todo.objects.create(
                Task_Name=Task_Name,
                Task_Priority=Task_Priority,
                Task_Date=aware_datetime,

            )
        except ValueError as e:
            return HttpResponse(f"Invalid date format: {str(e)}", status=400)
    tasks = Tasks_Todo.objects.all().order_by('-id')
    return render(request, 'work_todo.html', {
        'tasks': tasks,
        'now': timezone.now()
    })

def delete_todo(request,id):
    del_todo = Tasks_Todo.objects.get(id=id)
    del_todo.delete()
    return redirect('work_todo')

def work_canva(request):
    return render(request, 'work_canva.html', {'current_page': 'work'}) 

def work_notes(request):
    if request.method == "POST":
        Note_name = request.POST.get("Note_name")
        Note_image = request.FILES.get("Note_image")
        Note_code = request.POST.get("Note_code")
        Note_Priority = request.POST.get("Note_Priority")
        Note_Description = request.POST.get("Note_Description")
        Notes.objects.create(
            Note_name=Note_name,
            Note_image=Note_image,
            Note_code=Note_code,
            Note_Priority=Note_Priority,
            Note_Description=Note_Description,
        )
    notes_list = Notes.objects.all() 
    return render(request, 'work_notes.html', {'Notes': notes_list, 'current_page': 'work'})

def work_stack(request):
    return render(request, 'work_stack.html', {'current_page': 'work'}) 

def password(request):
   paswords = Password.objects.all()
   passcode_Data = {'current_page': 'password', 'paswords': paswords}
   if request.method == "POST":
      service_name = request.POST.get("service_name")
      service_username = request.POST.get("service_username")
      service_password = request.POST.get("service_password")
      Password.objects.create(
         service_name=service_name,
         service_username=service_username,
         service_password=service_password
      )
      paswords = Password.objects.all()
      passcode_Data = {'current_page': 'password', 'paswords': paswords}
   return render(request, 'password.html', passcode_Data)

def delete_pass(request,id):
   del_pass = Password.objects.get(id=id)
   del_pass.delete()
   return redirect('password')

def profile(request):
   return render(request,'profile.html')