from django.urls import path
from .views import (
    CheckEligibilityAPIView,
    MyEligibilityListAPIView
)

urlpatterns = [

    path(
        "check-eligibility/",
        CheckEligibilityAPIView.as_view()
    ),

    path(
        "my-eligibility/",
        MyEligibilityListAPIView.as_view()
    ),
]
