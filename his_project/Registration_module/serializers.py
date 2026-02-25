from rest_framework import serializers
from .models import Citizen, Application
import re


# Citizen Serializer

class CitizenSerializer(serializers.ModelSerializer):

    class Meta:
        model = Citizen
        fields = "__all__"
        read_only_fields = ["created_by", "created_at"]


    def validate_state(self, value):

        if value.lower() != "new jersey":
            raise serializers.ValidationError(
                "Only New Jersey citizens allowed"
            )

        return value


    def validate_phone(self, value):

        if not re.match("^[6-9][0-9]{9}$", value):
            raise serializers.ValidationError(
                "Invalid phone number"
            )

        return value


    def validate_age(self, value):

        if value < 0 or value > 120:
            raise serializers.ValidationError(
                "Invalid age"
            )

        return value


    def validate_income(self, value):

        if value < 0:
            raise serializers.ValidationError(
                "Income cannot be negative"
            )

        return value


# Application Create Serializer

class ApplicationCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Application
        fields = ["citizen", "plan"]


    def validate(self, data):

        if Application.objects.filter(
            citizen=data["citizen"],
            plan=data["plan"]
        ).exists():

            raise serializers.ValidationError(
                "Already applied for this plan"
            )

        return data


# Application Read Serializer

class ApplicationSerializer(serializers.ModelSerializer):

    citizen_name = serializers.CharField(
        source="citizen.first_name",
        read_only=True
    )

    plan_name = serializers.CharField(
        source="plan.plan_name",
        read_only=True
    )

    class Meta:
        model = Application
        fields = "__all__"
