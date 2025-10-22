from django.db import models


class Quote(models.Model):
    text = models.TextField(max_length=500)
    author = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return f"{self.author}: {self.text[:30]}…"