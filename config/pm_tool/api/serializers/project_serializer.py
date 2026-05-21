from rest_framework import serializers

from organizations.models import OrganizationMember
from pm_tool.models import Project


class ProjectSerializer(serializers.ModelSerializer):

    class Meta:

        model = Project

        fields = [
            "id",
            "name",
            "description",
            "members",
            "status",
        ]

        read_only_fields = [
            "id",
        ]

    def validate_members(self, members):

        request = self.context.get("request")

        organization = request.organization

        for member in members:

            is_member = OrganizationMember.objects.filter(
                user=member,
                organization=organization
            ).exists()

            if not is_member:

                raise serializers.ValidationError(
                    f"{member.email} does not belong to this organization"
                )

        return members