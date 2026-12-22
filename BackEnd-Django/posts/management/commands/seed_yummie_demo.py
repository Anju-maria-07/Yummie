import json
from pathlib import Path

from django.core.management.base import BaseCommand

class Command(BaseCommand):

    def handle(self,*args,**options):
        self.stdout.write('Starting yummie demo data creation ...')