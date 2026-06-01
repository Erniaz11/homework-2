from django.db import models

class SiteSettings(models.Model):
    title = models.CharField(max_length=255)
