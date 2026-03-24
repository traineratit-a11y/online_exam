from django.contrib import admin
from .models import  *
# Register your models here.
admin.site.register(CustomUser)
admin.site.register(Department)
admin.site.register(Course)
admin.site.register(Order)
admin.site.register(UserExam)
admin.site.register(UserAnswer)
admin.site.register(Instructor)

# Inline for options (4 per question)
class OptionInline(admin.TabularInline):
    model = Option
    extra = 4         # show 4 blank options by default
    min_num = 4       # minimum options required
    max_num = 4       # maximum options allowed

# Question admin with inline options
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'course', 'marks')
    inlines = [OptionInline]