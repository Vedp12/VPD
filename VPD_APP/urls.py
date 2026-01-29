from django.urls import path
from VPD_APP.views import *
from django.conf.urls.static import static 
from django.conf import settings

urlpatterns= [
   path('', front, name="front"),
   path('home', home, name="home"),
   path('work', work, name="work"),
   path('work_todo', work_todo, name="work_todo"),
   path('work_canva', work_canva, name="work_canva"),
   path('work_notes', work_notes, name="work_notes"),
   path('work_stack', work_stack, name="work_stack"),
   path('password', password, name="password"),
   path('profile', profile, name="profile"),
   #! Delete 
   path('delete_pass/<int:id>', delete_pass, name="delete_pass"),
   path('delete_todo/<int:id>',delete_todo,name="delete_todo"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
