# TODO There's certainly more than one way to do this task, so take your pick.
from rest_framework.pagination import PageNumberPagination
from rest_framework.generics import ListAPIView
from .models import Post
from .serializers import PostSerializer

class DynamicPostPagination(PageNumberPagination):
    page_size = 1                # default page size
    page_size_query_param = "page_size"
    max_page_size = 50 # max number of posts per Page.

class PostListView(ListAPIView):
    queryset = Post.objects.all().order_by('timestamp')
    serializer_class = PostSerializer
    pagination_class = DynamicPostPagination
