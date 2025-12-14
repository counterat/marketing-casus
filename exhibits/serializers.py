from rest_framework import serializers
from .models import Exhibit, ExhibitSection, UserExhibit


class ExhibitSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExhibitSection
        fields = ["name", "description"]


class ExhibitSerializer(serializers.ModelSerializer):
    section = ExhibitSectionSerializer()
    
    class Meta:
        model = Exhibit
        fields = ["id", "title", "description", "image_urls", "qr_code_id", "section"]

class UserExhibitSerializer(serializers.ModelSerializer):
    exhibit = ExhibitSerializer()
    class Meta:
        model = UserExhibit
        fields = ["exhibit"]
    
