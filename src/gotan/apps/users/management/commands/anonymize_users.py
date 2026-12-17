from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db.models import F, Value
from django.db.models.functions import Concat

User = get_user_model()


class Command(BaseCommand):
    help = '''
    This command will anonymize user data.
    It will only affect users with a non-lukkien email address
    '''

    def _anonymize(self, users):
        # when the user model changes, this method should be updated accordingly
        users.update(
            username=Concat(Value('johndoe'), F('id')),
            first_name=Concat(Value('John'), F('id')),
            last_name='Doe',
            email=Concat(Value('user_'), F('id'), Value('@mailinator.com')),
        )

    def handle(self, *args, **options):
        non_lukkien_users = User.objects.exclude(email__icontains='lukkien.com')
        if not non_lukkien_users.count():
            self.stderr.write('no users to anonymize')
            return

        if input('This will anonymize {} users. Continue? [y]:'.format(non_lukkien_users.count())).lower() != 'y':
            return

        self._anonymize(non_lukkien_users)
        self.stdout.write('done')
