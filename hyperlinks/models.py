from django.db import models
from hyperlinks.settings import USE_MODELS

if USE_MODELS:

    class ExternalLink(models.Model):
        """ Used for storing external URLs in database for reference from
        other models, to avoid redundancy and ease maintenance """
        name = models.CharField(max_length=255, blank=True)
        url = models.URLField() # standard URL

        def __unicode__(self):
            if self.name:
                return unicode(self.name)
            else:
                return unicode(self.url)

        def get_absolute_url(self):
            return self.url
            
# class InternalLink(models.Model):
#     """ Used for storing internal links in djangolink:// format --
#     useful for some CMS, etc as a plugin, etc """
#     url = models.URLField(verify_exists=False) # djangolink:// format
