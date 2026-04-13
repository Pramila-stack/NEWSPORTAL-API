from django.urls import include, path
from rest_framework import routers

from api import views

router = routers.DefaultRouter()
router.register(r"users", views.UserViewSet)
router.register(r"groups", views.GroupViewSet)
router.register(r"categories",views.CategoryViewSet)
router.register(r"tags",views.TagViewSet)
router.register(r"posts",views.PostViewSet)
router.register(r"contacts",views.ContactViewSet)
router.register(r"advertisements",views.AdvertisementViewSet)


# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.
urlpatterns = [
    path("", include(router.urls)),
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
    path("draft-list/",views.DraftListview.as_view(),name="draft-list-api"),
    path("draft-detail/<int:pk>/",views.DraftDetailview.as_view(),name="draft-detail-api"),
    path("post-publish/",views.PostPublishViewSet.as_view(),name="post-publish-api"),
    path("our-team-list/",views.OurTeamListview.as_view(),name="our-team-list-api"),
    path("most-popular/",views.MostPopularPostListview.as_view(),name="most-popular-post-api"),
]