from rest_framework.test import APITestCase
from django.urls import reverse
from lms.models import Course, Enrollment
from users.models import User

class CourseAccessTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='test', password='pass')
        self.free_course = Course.objects.create(title='Free', slug='free', is_paid=False, published=True)
        self.paid_course = Course.objects.create(title='Paid', slug='paid', is_paid=True, price_cents=1000, published=True)

    def test_free_course_access(self):
        url = reverse('course-detail', args=[self.free_course.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_paid_course_blocked(self):
        url = reverse('course-detail', args=[self.paid_course.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 402)
        self.assertIn('needs_payment', response.data)

    def test_paid_course_enrolled(self):
        Enrollment.objects.create(user=self.user, course=self.paid_course, status='active')
        self.client.force_authenticate(self.user)
        url = reverse('course-detail', args=[self.paid_course.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
