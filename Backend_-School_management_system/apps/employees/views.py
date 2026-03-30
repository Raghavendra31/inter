
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from .serializers import AcademicOfficerSignupSerializer
from .models import EmployeeProfile


from .models import EmployeeProfile
from .serializers import EmployeeSerializer
from django.contrib.auth import get_user_model
User = get_user_model()


class EmployeeViewSet(viewsets.ModelViewSet):
    serializer_class = EmployeeSerializer


    def get_queryset(self):
        return EmployeeProfile.objects.select_related('user').all()

    @action(detail=False, methods=['get'])
    def count(self, request):
        count = self.get_queryset().count()
        return Response({"count": count})
    

class AcademicOfficerSignup(APIView):
    def post(self, request):
        serializer = AcademicOfficerSignupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Sent to admin for approval"})
        return Response(serializer.errors, status=400)


class AcademicOfficerLogin(APIView):
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        try:
            user = EmployeeProfile.objects.get(email=email)
        except EmployeeProfile.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=400)

        if not user.check_password(password):
            return Response({"error": "Invalid credentials"}, status=400)

        if not user.is_approved:
            return Response({"error": "Approval pending from admin"}, status=403)

        return Response({"message": "Login successful"})
