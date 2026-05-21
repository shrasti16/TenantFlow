from rest_framework.routers import DefaultRouter

from .views import project_views


router = DefaultRouter()

router.register(r"",project_views.ProjectViewSet,basename="projects")

urlpatterns = router.urls