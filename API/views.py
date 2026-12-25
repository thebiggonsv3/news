from rest_framework import generics
from .models import Article
from .serializers import ArticleSerializer

# Creates a list view for all articles and a detail view for individual articles
class ArticleList(generics.ListAPIView):
    queryset = Article.objects.all()[:250]
    serializer_class = ArticleSerializer

# Creates a detail view for individual articles
class ArticleDetail(generics.RetrieveAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer