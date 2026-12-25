from rest_framework import generics
from .models import Article
from .serializers import ArticleSerializer

# Creates a list view for all articles and a detail view for individual articles
class ArticleList(generics.ListAPIView):
    serializer_class = ArticleSerializer

    def get_queryset(self):
        return (
            Article.objects.only(
                "title", "datePublished", "link", "summary", "RSS"
            )
            .order_by("-publishedTimestamp", "-title")[:250]
        )

# Creates a detail view for individual articles
class ArticleDetail(generics.RetrieveAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer