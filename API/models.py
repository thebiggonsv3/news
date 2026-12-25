from django.db import models

# Defines the Article model with fields for title, date published, link, and summary
class Article(models.Model):
    title = models.TextField(primary_key=True)
    datePublished = models.TextField(db_column="datePublished")
    publishedTimestamp = models.IntegerField(db_column="publishedTimestamp")
    link = models.TextField()
    summary = models.TextField()
    RSS = models.TextField(db_column="RSS")

    class Meta:
        db_table = "articles"
        managed = False
        indexes = [
            models.Index(
                fields=["-publishedTimestamp", "-title"],
                name="idx_article_timestamp",
            )
        ]

    def __str__(self):
        return self.title