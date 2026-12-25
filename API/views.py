from rest_framework import generics
from email.utils import parsedate_to_datetime
from datetime import timezone
from .models import Article
from .serializers import ArticleSerializer


def publication_timestamp(article):
    value = article.datePublished or ""
    try:
        parsed = parsedate_to_datetime(value)
        if parsed is not None:
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return parsed.timestamp()
    except (TypeError, ValueError, OverflowError):
        pass

    try:
        from datetime import datetime
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.timestamp()
    except (TypeError, ValueError, OverflowError):
        return 0

# Creates a list view for all articles and a detail view for individual articles
class ArticleList(generics.ListAPIView):
    serializer_class = ArticleSerializer

    def get_queryset(self):
        articles = sorted(Article.objects.all(), key=publication_timestamp, reverse=True)
        return articles[:250]

# Creates a detail view for individual articles
class ArticleDetail(generics.RetrieveAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer