from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from users.permissions import IsAdmin
from Registration_module.models import Application
from .models import Benefit
from .services import release_benefit


class ReleaseBenefitAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):

        app_id = request.data.get("application_id")

        if not app_id:
            return Response({"error": "Application ID required"}, status=400)

        try:
            application = Application.objects.get(id=app_id)
        except Application.DoesNotExist:
            return Response({"error": "Invalid Application"}, status=404)

        if application.status != "APPROVED":
            return Response({"error": "Not Approved"}, status=400)

        if hasattr(application, "benefit"):
            return Response({"error": "Already Paid"}, status=400)

        benefit = release_benefit(application)

        # EMAIL PART
        citizen = application.citizen

        from .email_services import send_payment_mail

        send_payment_mail(
            citizen.email,
            citizen.first_name,
            application.app_no,
            benefit.amount
        )

        return Response({
            "message": "Benefit Released & Email Sent",
            "amount": benefit.amount
        })
