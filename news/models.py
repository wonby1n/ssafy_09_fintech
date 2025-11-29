from django.db import models

class News(models.Model):
    title = models.CharField(max_length=200)
    link = models.URLField(unique=True)
    description = models.TextField()
    pub_date = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_bookmarked = models.BooleanField(default=False) # 북마크 필드 추가

    def __str__(self):
        return self.title