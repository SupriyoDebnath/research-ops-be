from rest_framework import viewsets
from .models import Organization
from .serializers import OrganizationSerializer

class OrganizationViewset(viewsets.ModelViewSet):
    queryset = Organization.objects.all().order_by("-created_at")
    serializer_class = OrganizationSerializer

