from django.urls import path
from .views import *


urlpatterns = [
    path('',index, name='home'),
    path('cnt/', contact, name='cnt'),
    path('ctg/<slug>/', category, name='ctg'),
    path('srch/', search, name='srch'),
    path('view/<int:pk>/', view, name='view')
]
