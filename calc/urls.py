from django.urls import include, path
from . import views
from django.http import HttpResponse


urlpatterns=[
    path('',views.home,name='home'),
    path('add',views.add,name="add"),
    path('accounts/',include('accounts.urls')),
    
]













