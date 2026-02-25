from django.urls import path
from .views import (
    AdminPlanListCreateAPIView,
    AdminPlanDetailAPIView,
    CaseWorkerPlanListAPIView
)

urlpatterns = [

    path(
        'admin/plans/',
        AdminPlanListCreateAPIView.as_view()
    ),

    path(
        'admin/plans/<int:pk>/',
        AdminPlanDetailAPIView.as_view()
    ),

    path(
        'caseworker/plans/',
        CaseWorkerPlanListAPIView.as_view()
    ),
]
