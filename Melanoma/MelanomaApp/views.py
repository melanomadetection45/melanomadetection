from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from MelanomaApp.models import *

# Create your views here.

class LoginPage(View):
    def get(self, request):
        return render(request, "login.html")
    def post(self,request):
        username1=request.POST['username']
        password1=request.POST['password']
        login_obj=LoginTable.objects.get(username=username1,password=password1)
        if login_obj.user_type=='admin':
            return HttpResponse('''<script>alert("adminhome");window.location="/HomePage";</script>''')
class ImagePage(View):
    def get(self, request):
        return render(request, "Image.html")
class ManageuserPage(View):
    def get(self, request):
        d=UserTable.objects.all()
        return render(request, "manageuser.html",{'users':d})
class RegistrationPage(View):
    def get(self, request):
        return render(request, "Registration.html")
class ReportPage(View):
    def get(self, request):
        return render(request, "Report.html")
class ViewcomplaintsPage(View):
    def get(self, request):
        d=RepliesTable.objects.all()
        return render(request, "Viewcomplaints.html",{'users':d})
    
class ComplaintReply(View):
    def post(self, request,c_id):
        reply=request.POST['reply']
        obj=RepliesTable.objects.get(id=c_id)
        obj.replies=reply
        obj.save()
        return redirect('ViewcomplaintsPage')

class ViewfeedbackPage(View):
    def get(self, request):
        d=FeedbackTable.objects.all()
        return render(request, "Viewfeedback.html",{'users':d})

class HomePage(View):
    def get(self, request):
        return render(request, "home.html")