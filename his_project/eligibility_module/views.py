from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from users.permissions import IsAdmin


from Registration_module.models import Application
from .models import Eligibility
from .serializers import EligibilitySerializer
from .services import check_eligibility

# Create your views here.

class CheckEligibilityAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]


    def post(self, request):

        app_id = request.data.get("application_id")

        if not app_id:
            return Response(
                {"error": "Application ID required"},
                status=400
            )

        try:
            application = Application.objects.get(id=app_id)
        except Application.DoesNotExist:
            return Response(
                {"error": "Invalid Application"},
                status=404
            )

        # Prevent duplicate checking
        if hasattr(application, "eligibility"):
            return Response(
                {"error": "Already checked"},
                status=400
            )

        result, reason = check_eligibility(application)

        eligibility = Eligibility.objects.create(
            application=application,
            result=result,
            reason=reason
        )

        # Update application status
        application.status = result
        application.save()

        serializer = EligibilitySerializer(eligibility)

        return Response(serializer.data, status=201)


class MyEligibilityListAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]


    def get(self, request):

        data = Eligibility.objects.filter(
            application__caseworker=request.user
        )

        serializer = EligibilitySerializer(data, many=True)

        return Response(serializer.data)
