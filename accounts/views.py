from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED,HTTP_400_BAD_REQUEST
from .serializers import UserSerialiser
# from django.contrib.auth.models import User
from .models import CustomUsers
# Create your views here.
class UserRegistration(APIView):
    def get(self,request):
        obj_data = CustomUsers.objects.all()
        s_obj = UserSerialiser(data=obj_data)
        if s_obj.is_valid() == True:
            return Response(data=obj_data,status=HTTP_200_OK)

    def post(self,request):
        s_obj = UserSerialiser(data=request.data)
        if s_obj.is_valid() == True:
            u_obj = s_obj.save()#saving in serialiser object
            u_obj.set_password(s_obj.validated_data['password'])
            u_obj.save()#saving in db tbale data

            return Response(status=HTTP_201_CREATED)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)