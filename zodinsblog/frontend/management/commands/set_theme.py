import os
from pathlib import Path
from random import choice

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):

    def add_arguments(self, parser):
        theme_path = settings.BASE_DIR / 'frontend/static/css'
        try:
            themes = os.listdir(theme_path)
            themes = [f for f in themes if f.endswith('.css')]
            themes = [t.replace('.min.css', '') for t in themes]
            themes.sort()
            self.theme_choices = themes
        except:
            self.theme_choices = []
        parser.add_argument(
            '--theme',
            dest='theme',
            type=str,
            required=False,
            choices=self.theme_choices
        )
        parser.add_argument(
            '--random',
            dest='is_random',
            action='store_true'
        )

    def handle(self, *args, **options):
        is_random = options.get('is_random', False)
        all_themes = self.theme_choices.copy()
        theme_env = settings.BULMA_ENV_PATH
        theme_env = Path(theme_env)
        if theme_env.exists():
            with open(theme_env, 'r') as file:
                current = file.read().strip().lower()
        else:
            current = 'none'
        theme = options.get('theme', None)
        if is_random or theme is None:
            if current in all_themes:
                all_themes.remove(current)
            theme = choice(all_themes)
        if not theme:
            self.stderr.write(
                f'ERROR: Missing required argument "--theme" or optional flag "--random".'
            )
            raise CommandError()
        theme = theme.lower()
        all_themes.append(current)
        if theme not in all_themes:
            self.stderr.write(
                f'ERROR: Theme "{theme}" is not a valid theme name. Please try again and make sure your target theme has a static file in "frontend/static/css"'
            )
            raise CommandError()
        with open(theme_env, 'w') as file:
            file.write(theme)
        self.stdout.write(
            f'SUCCESS: Your project is now configured to use theme "{theme}" for Bulma CSS.'
        )