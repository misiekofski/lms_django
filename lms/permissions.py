from rest_framework import permissions
from .models import Enrollment

class IsEnrolledOrFree(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if not obj.is_paid:
            return True
        return Enrollment.objects.filter(user=request.user, course=obj, status='active').exists()

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS or request.user.is_staff
