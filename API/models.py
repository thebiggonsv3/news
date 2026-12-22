from django.db import models


class Article(models.Model):
    title = models.TextField(primary_key=True)
    datePublished = models.TextField(db_column="datePublished")
    link = models.TextField()
    summary = models.TextField()

    class Meta:
        db_table = "articles"
        managed = False

    def __str__(self):
        return self.title