from rest_framework import permissions

class AllowOnlyAnonymousToCreate(permissions.BasePermission):
    def has_permission(self, request, view):
        print(request.user, view.action)
        if view.action == "create":
            return  (request.user is  None)
        return bool(request.user)

class AllowOnlyAuthenticated(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user)