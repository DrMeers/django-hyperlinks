#!/usr/bin/env python

from distutils.core import setup

setup(name='django-hyperlinks',
      version='0.1',
      description='Form-based embeddable hyperlinks for Django',
      author='Simon Meers',
      author_email='simon@simonmeers.com',
      url='http://bitbucket.org/drmeers/django-hyperlinks/',
      packages=['hyperlinks', 'hyperlinks.templatetags',],
     )
