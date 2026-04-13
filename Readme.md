<!-- For publish view,it is not a CRUD so we use APIView -->
Serializers.py
post publish garna lai id vaye hunch so we make id 

<!-- class PostPublishSerializer(serializers.Serializer):
    id = serializers.IntegerField() -->
we use Serializer instead of ModelSerializer kinavane hamile model sanga kaam garnu chaina
and id should be integer field vaneko

<!-- Now in views.py -->
from rest_framework.views import APIView
from rest_framework import status

class PostPublishViewSet(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self,request,*args,**kwargs):
<!-- # print(request.data) -- just to see the id that comes and sends as data -->jun data aaucha tyo post-publish serializser ma pathaucha
        serializer = PostPublishSerializer(data = request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.data
<!-- This line is imp for checking valid -->
<!-- publish the post -->

jun id aako cha teslai post garna paro tesiale tyo id vako post lai liyera tesko published_at ma dateandtime rakhnu paro
            post = Post.objects.get(pk=data["id"])
            post.published_at = timezone.now()
            post.save()

            serialized_data = PostSerializer(post).data
            return Response(serialized_data,status=status.HTTP_200_OK)
<!-- We can do for post,patch but we only need post for now so  -->
yesma data chai request.data ma aaucha (data = request.data) pahila chai request.post ma thyo

<!-- Now urls.py -->
path("post-publish/",views.PostPublishViewSet.as_view(),name="post-publish-api"),

<!-- Repeat the process in postman with the url of the first "/" ifykyk -->

OurTeam
<!-- OurTeam-views.py -->
class OurTeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = OurTeam
        fields = "__all__"

<!-- views.py -->
Since it is also only for listing ,we use ListAPIView

class OurTeamListView(ListAPIView):
    queryset = OurTeam.objects.all()
    serializer_class = OurTeamSerializer
    permission_classes = [permissions.AllowAny] #allowed by everyone.

<!-- urls.py -->

path("our-team-list/",views.OurTeamListView.as_view(),name="our-team-list-api"),

<!-- most popular -->
views.py
class MostPopularPostListView(ListAPIView):
    queryset = Post.objects.filter(published_at__isnull=False,status="active").order_by("-published_at")[:5]
    serializer_class = PostSerializer
    permission_classes = [permissions.AllowAny]

<!-- urls.py -->
path("most-popular-list/",views.MostPopularPostListView.as_view(),name="most-popular-list-api"),

<!-- Now make a file in postman inside posts folder(dont have to make a separate folder for most_popular) -->
Remember that the first urls of the urls is supposed to match the postman one.not the other urls.

<!-- Advertisement -->

serializers.py
<!-- class AdvertisementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advertisement
        fields = "__all__" -->

create,update advertisement garna admin le but list,retrieve garna chai sable
which is similar to PostViewSet class PostViewSet(viewsets.ModelViewSet):nor TagViewSet
which has CRUD since we should update,create

<!-- Views.py -->
class AdvertisementViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows groups to be viewed or edited.
    """

    queryset = Advertisement.objects.all().order_by("name")
    serializer_class = AdvertisementSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_permissions(self):
        if self.action in ["list","retrieve"]:
            return[permissions.AllowAny()]
        return super().get_permissions()

<!-- urls.py -->
router.register(r"advertisements", views.AdvertisementViewSet)
