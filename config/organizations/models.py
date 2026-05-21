from django.db import models
from django.conf import settings
from core.models import BaseModel

class Organization(BaseModel):
    name = models.CharField(max_length=255)
    domain = models.SlugField(
                unique=True,
                null=True,
                blank=True
            )
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.name


class OrganizationMember(BaseModel):

    class RoleChoices(models.TextChoices):
        OWNER = "OWNER", "Owner"
        ADMIN = "ADMIN", "Admin"
        MEMBER = "MEMBER", "Member"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="organization_memberships"
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="members"
    )

    role = models.CharField(
        max_length=20,
        choices=RoleChoices.choices,
        default=RoleChoices.MEMBER
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "organization")

    def __str__(self):
        return f"{self.user.email} - {self.organization.name}"