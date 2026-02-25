from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsCaseWorker
from plans_app.models import Plan
from .services import send_registration_notice

from .models import Citizen, Application
from .serializers import (
    CitizenSerializer,
    ApplicationSerializer,
    ApplicationCreateSerializer
)



class CitizenRegistrationAPIView(APIView):

    permission_classes = [IsAuthenticated, IsCaseWorker]


    def post(self, request):

        plan_id = request.data.get("plan")

        if not plan_id:
            return Response(
                {"error": "Plan is required"},
                status=400
            )

        try:
            plan = Plan.objects.get(id=plan_id)
        except Plan.DoesNotExist:
            return Response(
                {"error": "Invalid Plan"},
                status=400
            )

        data = request.data.copy()
        data.pop("plan")

        serializer = CitizenSerializer(data=data)

        if serializer.is_valid():

            citizen = serializer.save(
                created_by=request.user
            )

            # Auto create application
            Application.objects.create(
                citizen=citizen,
                plan=plan,
                caseworker=request.user,
                status="PENDING"
            )
            send_registration_notice(citizen,Application)
            return Response(
                {"message": "Citizen Registered & Application Created"},
                status=201
            )

        return Response(serializer.errors, status=400)

class MyCitizenListAPIView(APIView):

    permission_classes = [IsAuthenticated, IsCaseWorker]


    def get(self, request):

        citizens = Citizen.objects.filter(
            created_by=request.user
        )

        serializer = CitizenSerializer(
            citizens,
            many=True
        )

        return Response(serializer.data)

class ApplyPlanAPIView(APIView):

    permission_classes = [IsAuthenticated, IsCaseWorker]

    def post(self, request):

        serializer = ApplicationCreateSerializer(data=request.data)

        if serializer.is_valid():

            citizen = serializer.validated_data["citizen"]
            plan = serializer.validated_data["plan"]

            # ✅ CHECK: Already applied or not
            if Application.objects.filter(
                citizen=citizen,
                plan=plan
            ).exists():

                return Response(
                    {"error": "Citizen already applied for this plan"},
                    status=400
                )

            # ✅ SAVE if not duplicate
            serializer.save(
                caseworker=request.user,
                status="PENDING"
            )

            return Response(
                {"message": "Plan Applied Successfully"},
                status=201
            )

        return Response(serializer.errors, status=400)

class MyApplicationListAPIView(APIView):

    permission_classes = [IsAuthenticated, IsCaseWorker]


    def get(self, request):

        apps = Application.objects.filter(
            caseworker=request.user
        )

        serializer = ApplicationSerializer(
            apps,
            many=True
        )

        return Response(serializer.data)

class CancelApplicationAPIView(APIView):

    permission_classes = [IsAuthenticated, IsCaseWorker]


    def delete(self, request, pk):

        try:
            app = Application.objects.get(
                id=pk,
                caseworker=request.user
            )
        except Application.DoesNotExist:
            return Response(
                {"error": "Not Found"},
                status=404
            )

        if app.status != "PENDING":
            return Response(
                {"error": "Cannot cancel processed application"},
                status=400
            )

        app.status = "CANCELLED"
        app.save()

        return Response(
            {"message": "Application Cancelled"}
        )

