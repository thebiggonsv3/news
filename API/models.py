from django.db import models

# Defines the Article model with fields for title, date published, link, and summary
class Article(models.Model):
    title = models.TextField(primary_key=True)
    datePublished = models.TextField(db_column="datePublished")
    link = models.TextField()
    summary = models.TextField()
    RSS = models.TextField(db_column="RSS")

    class Meta:
        db_table = "articles"
        managed = False

    def __str__(self):
        return self.title