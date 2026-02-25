
from django.urls import path
from .views import *

urlpatterns = [

    # Citizen
    path("citizens/", CitizenRegistrationAPIView.as_view()),
    path("my-citizens/", MyCitizenListAPIView.as_view()),

    # Application
    path("apply-plan/", ApplyPlanAPIView.as_view()),
    path("my-applications/", MyApplicationListAPIView.as_view()),
    path("applications/<int:pk>/cancel/", CancelApplicationAPIView.as_view()),

]
