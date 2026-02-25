from django.urls import path
from .views import (ProfileAPIView,DashboardAPIView,
                    CaseWorkerListCreateAPIView,CaseWorkerDetailAPIView)


urlpatterns = [

    path('profile/', ProfileAPIView.as_view()),
    path('dashboard/', DashboardAPIView.as_view()),
    # List + Create
    path(
        'admin/caseworkers/',
        CaseWorkerListCreateAPIView.as_view()),


    path(
        'admin/caseworkers/<int:pk>/',
        CaseWorkerDetailAPIView.as_view()),
]


