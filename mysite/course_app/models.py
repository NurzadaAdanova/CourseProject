from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(AbstractUser):
    full_name = models.CharField(max_length=34)
    bio = models.TextField(null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(18), MaxValueValidator(65)], null=True, blank=True)

class Teacher(UserProfile):
    experience = models.PositiveSmallIntegerField(default=1)


class Student(UserProfile):
    pass

class Links(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='links_student')
    links_url = models.URLField()

class Category(models.Model):
    category_name = models.CharField(max_length=34)

    def __str__(self):
        return self.category_name

COURSE_LEVEL = (
        ('Beginner', 'Beginner'),
        ('Inter', 'Inter'),
        ('Adverse', 'Adverse')
    )

class Course(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=34)
    description = models.TextField()
    level = models.CharField(max_length=15, choices=COURSE_LEVEL, default='beginner')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    update_at = models.DateTimeField(auto_now=True)
    video_url = models.URLField(null=True, blank=True)


    def __str__(self):
        return self.course_name

LESSON_TYPE = (
        ('тест', 'тест'),
        ('текст', 'текст'),
        ('файл', 'файл')
)
class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lesson_course')
    name_lesson = models.CharField(max_length=32)
    title = models.CharField(max_length=32)
    video_url = models.URLField(null=True, blank=True)
    type = models.CharField(max_length=15, choices=LESSON_TYPE, default='текст')
    content = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name_lesson


class Assignment(models.Model):
    name_assignment = models.CharField(max_length=32)
    title = models.CharField(max_length=32)
    description = models.TextField()
    level = models.CharField(max_length=15, choices=COURSE_LEVEL, default='beginner')
    due_date = models.DateTimeField()
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='lessons_course')
    students = models.ManyToManyField(UserProfile, related_name='students')

    def __str__(self):
        return self.name_assignment


class Exam(models.Model):
    name_exam = models.CharField(max_length=32)
    title = models.CharField(max_length=32)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    passing_score = models.PositiveSmallIntegerField()
    questions = models.PositiveSmallIntegerField(default=1)


    def __str__(self):
        return self.name_exam

class Certificate(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='student_certificate')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course_certificate')
    issued_at = models.DateField(auto_now_add=True)
    certificate_file = models.FileField(upload_to='certificate_file')


class Review(models.Model):
    user = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='user_review')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='course_review')
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()









    



