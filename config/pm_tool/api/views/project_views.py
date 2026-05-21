from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from pm_tool.models import Project

from .serializers import ProjectSerializer


class ProjectViewSet(ModelViewSet):

    serializer_class = ProjectSerializer

    permission_classes = [IsAuthenticated]

    queryset = Project.objects.all()

    def get_queryset(self):

        organization = self.request.organization

        if not organization:
            return Project.objects.none()

        return Project.objects.filter(
            organization=organization
        ).distinct()

    def perform_create(self, serializer):

        serializer.save(
            organization=self.request.organization,
            created_by=self.request.user
        )