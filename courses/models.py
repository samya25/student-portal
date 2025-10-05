from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100, default="Unnamed Course")  # make sure this exists
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Grade(models.Model):
    value = models.CharField(max_length=5)
    comments = models.TextField(blank=True)
    enrollment = models.ForeignKey('students.Enrollment', on_delete=models.CASCADE, related_name='grades')

    def __str__(self):
        return f"{self.enrollment} - {self.value}"

class Announcement(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='announcements')
    created_on = models.DateTimeField(auto_now_add=True)
    created_by = models.CharField(max_length=100)  # or link to User if needed

    def __str__(self):
        return f"{self.course.name} - {self.title}"
