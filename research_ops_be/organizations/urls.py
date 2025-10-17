from django.urls import include, path
from rest_framework import routers
from .views import OrganizationViewset

router = routers.DefaultRouter(trailing_slash=False)
router.register(r"organizations", OrganizationViewset)

urlpatterns = [
    path("", include(router.urls)),
]