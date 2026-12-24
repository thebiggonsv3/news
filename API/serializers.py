from rest_framework import serializers
from .models import Article

# Defines the serializer for the Article model
class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ("title", "datePublished", "link", "summary", "RSS")