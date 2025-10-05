from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.apps import apps

class Command(BaseCommand):
    help = "Create Admin, Teacher, Student groups and assign permissions"

    def handle(self, *args, **options):
        # Roles
        roles = {
            'Admin': {'all_permissions': True},
            'Teacher': {
                # Teachers: manage courses, announcements, grade students
                'courses.Course': ['add','change','view'],
                'courses.Announcement': ['add','change','view','delete'],
                'courses.Grade': ['add','change','view'],
            },
            'Student': {
                # Students: view their own profile, view courses, view announcements
                'students.StudentProfile': ['view'],
                'courses.Course': ['view'],
                'courses.Announcement': ['view'],
            },
        }

        for role_name, rules in roles.items():
            group, _ = Group.objects.get_or_create(name=role_name)
            if rules.get('all_permissions'):
                group.permissions.set(Permission.objects.all())
                self.stdout.write(f"{role_name}: assigned all perms")
                continue

            perms_to_add = []
            for model_label, actions in rules.items():
                app_label, model_name = model_label.split('.')
                model = apps.get_model(app_label, model_name)
                ctype = ContentType.objects.get_for_model(model)
                for action in actions:
                    codename = f"{action}_{model._meta.model_name}"
                    try:
                        perm = Permission.objects.get(content_type=ctype, codename=codename)
                        perms_to_add.append(perm)
                    except Permission.DoesNotExist:
                        self.stderr.write(f"Missing permission {codename}")

            group.permissions.set(perms_to_add)
            self.stdout.write(f"{role_name}: set {len(perms_to_add)} permissions")
