from rest_framework import serializers
from .models import Course, Lesson, Order, Enrollment, Payment

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'slug', 'description', 'is_paid', 'price_cents', 'currency', 'published']

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'course', 'title', 'content_type', 'content_url', 'order_index', 'duration_seconds']

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'user', 'course', 'amount_cents', 'currency', 'status', 'stripe_checkout_session_id', 'stripe_payment_intent_id', 'created_at', 'updated_at']

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ['id', 'user', 'course', 'status', 'purchased_at', 'order']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'order', 'stripe_charge_id', 'amount_cents', 'status', 'raw_payload']
