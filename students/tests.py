from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from courses.models import Course, Announcement, Enrollment, Grade

User = get_user_model()

# ================================
# Account (Signup/Login) Tests
# ================================
class AccountTests(TestCase):

    def test_signup_success(self):
        """Test that a user can sign up successfully"""
        resp = self.client.post(reverse('accounts:signup'), {
            'username': 'bob',
            'email': 'bob@example.com',
            'password1': 'TestPass123',
            'password2': 'TestPass123'
        })
        self.assertEqual(resp.status_code, 302)  # Redirect after signup
        self.assertTrue(User.objects.filter(username='bob').exists())

    def test_signup_password_mismatch(self):
        """Test that signup fails if passwords do not match"""
        resp = self.client.post(reverse('accounts:signup'), {
            'username': 'alice',
            'email': 'alice@example.com',
            'password1': 'pass1234',
            'password2': 'different'
        })
        self.assertEqual(resp.status_code, 200)  # Should render form again
        self.assertFalse(User.objects.filter(username='alice').exists())

    def test_login_success(self):
        """Test that a registered user can login"""
        User.objects.create_user(username='john', email='john@example.com', password='pass1234')
        resp = self.client.post(reverse('accounts:login'), {
            'username': 'john',
            'password': 'pass1234'
        })
        self.assertEqual(resp.status_code, 302)  # Redirect after login

# ================================
# Teacher Permission Tests
# ================================
class TeacherPermissionTests(TestCase):

    def setUp(self):
        # Create groups
        self.student_group, _ = Group.objects.get_or_create(name='Student')
        self.teacher_group, _ = Group.objects.get_or_create(name='Teacher')
        self.admin_group, _ = Group.objects.get_or_create(name='Admin')

        # Create teacher user
        self.teacher = User.objects.create_user('teacher', 'teacher@example.com', 'pass1234')
        self.teacher.groups.add(self.teacher_group)
        self.client.login(username='teacher', password='pass1234')

        # Create course
        self.course = Course.objects.create(code='C101', title='Intro to Testing')

    def test_teacher_can_view_course(self):
        """Teacher can access course detail page"""
        resp = self.client.get(reverse('courses:detail', args=[self.course.id]))
        self.assertEqual(resp.status_code, 200)

    def test_teacher_can_create_announcement(self):
        """Teacher can create announcements"""
        resp = self.client.post(reverse('courses:announcement_create', args=[self.course.id]), {
            'title': 'Exam',
            'content': 'Exam on Friday'
        })
        self.assertIn(resp.status_code, [200, 302])  # Depending on your view

    def test_non_teacher_cannot_view_course(self):
        """Regular user cannot access teacher-only course detail"""
        non_teacher = User.objects.create_user('student', 'student@example.com', 'pass1234')
        self.client.login(username='student', password='pass1234')
        resp = self.client.get(reverse('courses:detail', args=[self.course.id]))
        self.assertIn(resp.status_code, [302, 403])  # Redirect or forbidden

# ================================
# Admin Permission Tests
# ================================
class AdminPermissionTests(TestCase):

    def setUp(self):
        self.admin_group, _ = Group.objects.get_or_create(name='Admin')
        self.admin = User.objects.create_user('admin', 'admin@example.com', 'adminpass')
        self.admin.groups.add(self.admin_group)
        self.client.login(username='admin', password='adminpass')

        self.course = Course.objects.create(code='C102', title='Advanced Testing')

    def test_admin_can_delete_course(self):
        resp = self.client.post(reverse('courses:delete', args=[self.course.id]))
        self.assertIn(resp.status_code, [302, 200])
        self.assertFalse(Course.objects.filter(id=self.course.id).exists())
