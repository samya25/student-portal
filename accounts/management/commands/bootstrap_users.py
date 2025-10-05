from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

User = get_user_model()

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin','admin@example.com','AdminPass123')
            self.stdout.write('Created superuser: admin')

        # teacher
        if not User.objects.filter(username='teacher1').exists():
            t = User.objects.create_user('teacher1','t1@example.com','TeacherPass123')
            Group.objects.get(name='Teacher').user_set.add(t)
            self.stdout.write('Created teacher1')

        # student
        if not User.objects.filter(username='student1').exists():
            s = User.objects.create_user('student1','s1@example.com','StudentPass123')
            Group.objects.get(name='Student').user_set.add(s)
            # create StudentProfile
            from students.models import StudentProfile
            StudentProfile.objects.create(user=s, student_id='S1001', program='Computer Science')
            self.stdout.write('Created student1')
