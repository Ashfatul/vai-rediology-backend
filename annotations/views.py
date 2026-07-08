from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Image, Annotation
from .serializers import ImageSerializer, AnnotationSerializer

class ImageViewSet(viewsets.ModelViewSet):
    serializer_class = ImageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Allow viewing user's images
        return Image.objects.filter(user=self.request.user).order_by('-uploaded_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class AnnotationViewSet(viewsets.ModelViewSet):
    serializer_class = AnnotationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Return annotations for images owned by the user
        return Annotation.objects.filter(image__user=self.request.user)
