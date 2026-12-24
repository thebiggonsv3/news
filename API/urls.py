from django.urls import path
from .views import ArticleList, ArticleDetail

# Defines the URL patterns for the API endpoints
urlpatterns = [
    path("articles/", ArticleList.as_view(), name="article-list"),
    path("articles/<str:pk>/", ArticleDetail.as_view(), name="article-detail"),
]