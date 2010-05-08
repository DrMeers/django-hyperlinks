from hyperlinks.forms import Hyperlink
from django import forms

#---[ Simple example ]---------------------------------------------------------

from django.contrib.auth.models import User
class UserLink(Hyperlink):
    user = forms.ModelChoiceField(queryset=User.objects.all())

#---[ ExternalLink if USE_MODELS set ]-----------------------------------------
    
try:
    from hyperlinks.models import ExternalLink as ExternalLinkModel
    class ExternalLink(Hyperlink):
        name = 'External Link'
        link = forms.ModelChoiceField(queryset=ExternalLinkModel.objects.all())
except:
    pass # USE_MODELS probably == False

#---[ Example non-database link: ]---------------------------------------------

def _abbreviate_book_name(name):
    exceptions = {'Judges':'Jdg', 'Philemon':'Phm', 'Philippians':'Php'}
    if name in exceptions.keys(): return exceptions[name]
    return name.replace(' ','')[:3]

class BibleVerse(Hyperlink):
    BOOKS = ('Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 
             'Joshua', 'Judges', 'Ruth', '1 Samuel', '2 Samuel', '1 Kings', 
             '2 Kings', '1 Chronicles', '2 Chronicles', 'Ezra', 'Nehemiah', 
             'Esther', 'Job', 'Psalms', 'Proverbs', 'Ecclesiates', 
             'Song of Songs', 'Isaiah', 'Jeremiah', 'Lamentations', 
             'Ezekiel', 'Daniel', 'Hosea', 'Joel', 'Amos', 'Obadiah', 
             'Jonah', 'Micah', 'Nahum', 'Habakkuk', 'Zephaniah', 'Haggai', 
             'Zechariah', 'Malachi', 'Matthew', 'Mark', 'Luke', 'John', 
             'Acts', 'Romans', '1 Corinthians', '2 Corinthians', 
             'Galatians', 'Ephesians', 'Philippians', 'Colossians', 
             '1 Thessalonians', '2 Thessalonians', '1 Timothy', '2 Timothy', 
             'Titus', 'Philemon', 'Hebrews', 'James', '1 Peter', '2 Peter', 
             '1 John', '2 John', '3 John', 'Jude', 'Revelation')

    name = "Bible Reference" 
    book = forms.ChoiceField(
        choices=(tuple((_abbreviate_book_name(b),b) for b in BOOKS)))

    start_chapter = forms.IntegerField(min_value=1, max_value=200)
    start_verse = forms.IntegerField(min_value=1, max_value=200)
    end_chapter = forms.IntegerField(
        min_value=1, max_value=200, required=False,
        help_text="Leave blank if reference does not span multiple chapters")
    end_verse = forms.IntegerField(min_value=1, max_value=200, required=False,
                                   help_text="Leave blank for single verse")

    version = forms.ChoiceField(choices=(
            ('NIV','NIV'),
            ('ESV','ESV'),
            ), initial='NIV')
    
    template = "hyperlinks/examples/BibleVerse.html"

    def clean(self):
        cleaned_data = self.cleaned_data
        start_chapter = cleaned_data.get('start_chapter')
        start_verse = cleaned_data.get('start_verse')
        end_chapter = cleaned_data.get('end_chapter')
        end_verse = cleaned_data.get('end_verse')
        
        if end_chapter and end_chapter < start_chapter:
            raise forms.ValidationError('End chapter cannot be less than '
                                        'start chapter!')
        if end_chapter and not end_verse:
            raise forms.ValidationError('End verse must be provided if '
                                        'end chapter is set')

        if not end_chapter and end_verse and end_verse < start_verse:
            raise forms.ValidationError('End verse is less than start verse!')

        return cleaned_data

    def get_verse_range(self):
        range = '%d:%d' % (self.cleaned_data['start_chapter'],
                           self.cleaned_data['start_verse'])
        if self.cleaned_data['end_chapter']:
            range += '-%d:%d' % (self.cleaned_data['end_chapter'],
                                 self.cleaned_data['end_verse'])
        elif self.cleaned_data['end_verse']:
            range += '-%d' % self.cleaned_data['end_verse']
        return range

    def get_dynamic_content(self):
        return '%s %s' % (self.cleaned_data['book'], 
                          self.get_verse_range())

