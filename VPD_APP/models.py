from django.db import models
from django.utils import timezone

class Fronts(models.Model):
    front_name   = models.CharField(max_length=100)
    front_email  = models.EmailField()
    def __str__(self):
        return self.front_name

class Password(models.Model):
    service_name = models.CharField(max_length=100)
    service_username = models.CharField(max_length=100)
    service_password = models.CharField(max_length=100)

    def __str__(self):
        return self.service_name   

class Evettime(models.Model):
    name = models.CharField(max_length=100)
    even_date= models.DateTimeField()
    def __str__(self):
        return self.name

class Task_fol(models.Model):
    Task_Folder = models.CharField(max_length=100)
    def __str__(self):
        return self.Task_Folder

class Tasks_Todo(models.Model):
    Task_Name     = models.CharField(max_length=255)
    Task_Priority = models.CharField(max_length=255)
    Task_Date     = models.DateTimeField()
    Task_fol      = models.ForeignKey(Task_fol,null=True, blank=True, on_delete=models.CASCADE) 
    def __str__(self):
        return self.Task_Name
    
    def get_local_time(self):
        local_time = timezone.localtime(self.Task_Date)
        return local_time.strftime('%Y-%m-%d %H:%M:%S')
    
    def get_iso_format(self):
        local_time = timezone.localtime(self.Task_Date)
        return local_time.isoformat()    
    
class Notes(models.Model):
    Note_name        = models.CharField(max_length=200)
    Note_image       = models.ImageField(upload_to='images/', null=True, blank=True)
    Note_code        = models.CharField(max_length=200)
    Note_Priority    = models.CharField(max_length=255)
    Note_Description = models.CharField(max_length=1000)
    Note_Date        = models.DateTimeField(auto_now_add=True) # Automatically sets the date when the object is first created

    def __str__(self):
        return self.Note_name