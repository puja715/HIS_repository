from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Plan
from .serializers import PlanSerializer
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsAdmin, IsCaseWorker



# Create your views here.
class AdminPlanListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]


    def get(self, request):

        plans = Plan.objects.all()

        serializer = PlanSerializer(plans, many=True)

        return Response(serializer.data)



    def post(self, request):

        serializer = PlanSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {"message": "Plan Created"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=400)

class AdminPlanDetailAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]


    def get_object(self, pk):

        try:
            return Plan.objects.get(pk=pk)

        except Plan.DoesNotExist:
            return None



    def put(self, request, pk):

        plan = self.get_object(pk)

        if not plan:

            return Response(
                {"error": "Plan Not Found"},
                status=404
            )

        serializer = PlanSerializer(plan,data=request.data,partial=True)

        if serializer.is_valid():

            serializer.save()

            return Response({"message": "Plan Updated"})

        return Response(serializer.errors, status=400)



    def delete(self, request, pk):

        plan = self.get_object(pk)

        if not plan:

            return Response(
                {"error": "Plan Not Found"},
                status=404
            )

        plan.status = False
        plan.save()

        return Response({"message": "Plan Deactivated"})


    def get(self, request, pk):

        try:
            plan = Plan.objects.get(id=pk)

        except Plan.DoesNotExist:

            return Response(
                {"error": "Plan not found"},
                status=404
            )

        serializer = PlanSerializer(plan)

        return Response(serializer.data)


class CaseWorkerPlanListAPIView(APIView):

    permission_classes = [IsAuthenticated, IsCaseWorker]


    def get(self, request):

        plans = Plan.objects.filter(status=True)

        serializer = PlanSerializer(plans, many=True)

        return Response(serializer.data)
