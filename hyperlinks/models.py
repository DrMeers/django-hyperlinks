from django.db import models

from .settings import USE_MODELS

if USE_MODELS:

    class ExternalLink(models.Model):
        """ Used for storing external URLs in database for reference from
        other models, to avoid redundancy and ease maintenance """
        name = models.CharField(max_length=255, blank=True)
        url = models.URLField()  # standard URL

        def __str__(self):
            if self.name:
                return str(self.name)
            else:
                return str(self.url)

        def get_absolute_url(self):
            return self.url
