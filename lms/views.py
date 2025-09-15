from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Course, Lesson, Order, Enrollment
from .serializers import CourseSerializer, LessonSerializer, OrderSerializer, EnrollmentSerializer
from .permissions import IsEnrolledOrFree, IsAdminOrReadOnly
from django.shortcuts import get_object_or_404

class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Course.objects.filter(published=True)
    serializer_class = CourseSerializer

    @action(detail=True, methods=['get'])
    def lessons(self, request, pk=None):
        course = self.get_object()
        user = request.user
        if not course.is_paid or Enrollment.objects.filter(user=user, course=course, status='active').exists():
            lessons = course.lessons.order_by('order_index')
            return Response(LessonSerializer(lessons, many=True).data)
        return Response({'detail': 'Payment required', 'needs_payment': True}, status=402)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def purchase(self, request, pk=None):
        # Create Stripe Checkout Session, local Order, return checkout_url
        # Use idempotency key, handle pending order
        pass  # Stripe logic placeholder

class EnrollmentViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return Enrollment.objects.filter(user=self.request.user, status='active')
