import os

from django.conf import settings
from django.core.management.base import BaseCommand
from oauth2_provider.models import Application


class Command(BaseCommand):
    help = 'Create default OAuth2 application for password grant'

    def handle(self, *args, **options):
        if not Application.objects.filter(
                name=settings.APPLICATION_NAME).exists():
            Application.objects.create(
                name=settings.APPLICATION_NAME,
                client_type=Application.CLIENT_CONFIDENTIAL,
                authorization_grant_type=Application.GRANT_PASSWORD,
                client_id=os.environ.get('OAUTH_CLIENT_ID', 'client_id'),
                client_secret=os.environ.get('OAUTH_CLIENT_SECRET',
                                             'clent_secret')
            )
            self.stdout.write(self.style.SUCCESS('OAuth2 application created'))
        else:
            self.stdout.write('OAuth2 application already exists')
