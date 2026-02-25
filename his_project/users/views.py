from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from rest_framework import status

from .models import CaseWorkerProfile
from .serializers import (
    CaseWorkerCreateSerializer,
    CaseWorkerReadSerializer
)
from .permissions import IsAdmin


# Create your views here.


class ProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        user = request.user

        data = {
            "username": user.username,
            "email": user.email,
            "role": user.role
        }

        return Response(data)



class DashboardAPIView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        if request.user.role == "ADMIN":

            return Response({
                "role": "ADMIN",
                "message": "Welcome Admin"
            })

        return Response({
            "role": "CASEWORKER",
            "message": "Welcome CaseWorker"
        })


class CaseWorkerListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]


    # GET → All CaseWorkers
    def get(self, request):

        caseworkers = CaseWorkerProfile.objects.all()

        serializer = CaseWorkerReadSerializer(
            caseworkers,
            many=True
        )

        return Response(serializer.data)


    # POST → Create CaseWorker
    def post(self, request):

        serializer = CaseWorkerCreateSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {"message": "CaseWorker Created"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=400)


class CaseWorkerDetailAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]


    def get_object(self, pk):

        try:
            return CaseWorkerProfile.objects.get(pk=pk)

        except CaseWorkerProfile.DoesNotExist:
            return None

    def get(self, request, pk):

        caseworker = self.get_object(pk)

        if not caseworker:

            return Response(
                {"error": "CaseWorker not found"},
                status=404
            )

        serializer = CaseWorkerReadSerializer(caseworker)

        return Response(serializer.data)

    def put(self, request, pk):

        caseworker = self.get_object(pk)

        if not caseworker:

            return Response(
                {"error": "CaseWorker not found"},
                status=404
            )

        serializer = CaseWorkerCreateSerializer(
            caseworker,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {"message": "CaseWorker Updated"}
            )

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):

        caseworker = self.get_object(pk)

        if not caseworker:

            return Response(
                {"error": "CaseWorker not found"},
                status=404
            )

        user = caseworker.user

        user.is_active = False
        user.save()

        return Response(
            {"message": "CaseWorker Deactivated"},
            status=200
        )

