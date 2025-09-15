# Django project URLs placeholder
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from lms.views import CourseViewSet, EnrollmentViewSet
from payments.views import StripeWebhookView

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')

urlpatterns = [
	path('api/', include(router.urls)),
	path('api/payments/webhook/', StripeWebhookView.as_view()),
	path('api/auth/', include('users.urls')),
]
