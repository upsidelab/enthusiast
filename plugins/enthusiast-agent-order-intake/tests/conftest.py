"""Minimal Django bootstrap so this plugin's tests can run on their own.

The agent builds on ``enthusiast_domain``, whose models need an installed app and a ready
app registry to be imported. Nothing here queries them, so no database is configured.
"""

import django
from django.conf import settings

if not settings.configured:
    settings.configure(INSTALLED_APPS=["enthusiast_domain"], DATABASES={})
    django.setup()
