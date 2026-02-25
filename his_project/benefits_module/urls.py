from django.urls import path
from .views import ReleaseBenefitAPIView


urlpatterns = [

    path(
        "release-benefit/",
        ReleaseBenefitAPIView.as_view()
    ),
]
