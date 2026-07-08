from rest_framework import serializers
from .models import Image, Annotation

class AnnotationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Annotation
        fields = ['id', 'image', 'points', 'label', 'created_at']
        read_only_fields = ['id', 'created_at']

class ImageSerializer(serializers.ModelSerializer):
    annotations = AnnotationSerializer(many=True, read_only=True)
    user = serializers.ReadOnlyField(source='user.email')

    class Meta:
        model = Image
        fields = ['id', 'user', 'image', 'name', 'uploaded_at', 'annotations']
        read_only_fields = ['id', 'user', 'name', 'uploaded_at', 'annotations']
