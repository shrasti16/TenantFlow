from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from organizations.models import (
    Organization,
    OrganizationMember
)

from .serializers import OrganizationSerializer


class OrganizationViewSet(ModelViewSet):

    serializer_class = OrganizationSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        if not self.request.organization:
            return Organization.objects.none()

        return Organization.objects.filter(
            id=self.request.organization.id,
            members__user=self.request.user
        ).distinct()

    def perform_create(self, serializer):

        organization = serializer.save()

        OrganizationMember.objects.create(
            user=self.request.user,
            organization=organization,
            role=OrganizationMember.RoleChoices.OWNER,
        )