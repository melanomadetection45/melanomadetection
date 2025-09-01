from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from MelanomaApp.serializers import LoginSerializer, RegisterSerializer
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
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_400_BAD_REQUEST,HTTP_500_INTERNAL_SERVER_ERROR, HTTP_401_UNAUTHORIZED

class Studentreg(APIView):
    def post(self,request):
        print('========================',request.data)
        reg_serial=RegisterSerializer(data=request.data)
        login_serial=LoginSerializer(data=request.data) 

        regvalid=reg_serial.is_valid()
        loginvalid=login_serial.is_valid()

        if regvalid and loginvalid:
            login=login_serial.save(user_type='student')
            reg_serial.save(LOGINID=login)
            return Response({'message': 'Registration successful'}, status=HTTP_200_OK)
        else:
            return Response({'Registration error': reg_serial.errors if not regvalid else None,
                             'Login error': login_serial.errors if not loginvalid else None},
                             status=HTTP_400_BAD_REQUEST)


class LoginAPIView(APIView):
    def post(self, request):
        response_dict={}  
        username=request.data.get('username')
        password=request.data.get('password')
        try:
            if not username or not password:
                return Response({'Response': 'Login failed'}, status=HTTP_400_BAD_REQUEST)
            uname=LoginTable.objects.filter(username=username, password=password).first()
            if not uname:
                return Response({'Response': 'Login failed!'}, status=HTTP_400_BAD_REQUEST) 
            else:
                response_dict['message']= 'Login successful' 
                response_dict['user_type']= uname.user_type
                response_dict['userid']= uname.id
                return Response(response_dict, status=HTTP_200_OK)  
        except Exception as e:
            return Response({'Response':'Internal server error'}, status=HTTP_500_INTERNAL_SERVER_ERROR)
    
 


        
        
        
        
            
        
