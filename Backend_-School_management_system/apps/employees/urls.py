# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

from .views import AcademicOfficerSignup, AcademicOfficerLogin

router = DefaultRouter()




urlpatterns = [

    path('', include(router.urls)),
    
]

urlpatterns += [
    path('academic/signup/', AcademicOfficerSignup.as_view()),
    path('academic/login/', AcademicOfficerLogin.as_view()),
]