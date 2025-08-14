
from django.contrib import admin
from django.urls import path

from MelanomaApp.views import *

urlpatterns = [
    path('LoginPage', LoginPage.as_view(), name='LoginPage'),
    path('ImagePage', ImagePage.as_view(), name='ImagePage'),
    path('ManageuserPage', ManageuserPage.as_view(), name='ManageuserPage'),
    path('RegistrationPage', RegistrationPage.as_view(), name='RegistrationPage'),
    path('ReportPage', ReportPage.as_view(), name='ReportPage'),
    path('ViewcomplaintsPage', ViewcomplaintsPage.as_view(), name='ViewcomplaintsPage'),
    path('ViewfeedbackPage', ViewfeedbackPage.as_view(), name='ViewfeedbackPage'),
    path('HomePage', HomePage.as_view(), name='HomePage'),
    path('ComplaintReply/<int:c_id>', ComplaintReply.as_view(), name='ComplaintReply'),
  
]
