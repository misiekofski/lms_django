from django.contrib import admin
from .models import Course, Lesson, Order, Enrollment, Payment

admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Order)
admin.site.register(Enrollment)
admin.site.register(Payment)
