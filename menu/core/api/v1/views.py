from django.http import HttpResponse
from django.conf import settings
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListCreateAPIView
from bme.core.api.v1.serializers import HTMLEmailSerializer
from django.core.mail import EmailMultiAlternatives
# Create your views here.

def test_error(request):
    result = 0/0
    return HttpResponse({"result":result})



class test_html_email(ListCreateAPIView):
    feature_flag = "feature"
    serializer_class = HTMLEmailSerializer
    
    def  get(self, request, *args, **kwargs):
        return Response({"message":"Put your HTML email msg here....."})
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            subject = serializer.validated_data["subject"]
            body = serializer.validated_data["html_msg"]
            email_data = serializer.validated_data["recipient_list"]
            email_data_list = []
            for i in email_data.split(','):
                email_data_list.append(i)
            msg = EmailMultiAlternatives(
                subject,
                '', 
                settings.DEFAULT_FROM_EMAIL,  
                email_data_list
            )
            msg.attach_alternative(body, "text/html")
            msg.send()
            return Response({"msg":"Check mail box..."}, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    