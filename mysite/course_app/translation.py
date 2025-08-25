from .models import *
from modeltranslation.translator import TranslationOptions,register


@register(Course)
class CoursesTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description')


@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('name_lesson', 'content')


@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('name_assignment', 'description')


@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('name_exam',)



@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)