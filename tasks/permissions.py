from rest_framework import permissions


class IsCreatorOrAssignee(permissions.BasePermission):
    """
    Создатель имеет полный доступ, назначенный может только изменять статус и
    просматривать.
    """
    def has_object_permission(self, request, view, obj):
        # Разрешить безопасные методы всем аутентифицированным
        if request.method in permissions.SAFE_METHODS:
            return True
        # Полный доступ создателю
        if obj.created_by == request.user:
            return True
        # Назначенный может обновлять только статус
        if obj.assigned_to == request.user and request.method in ('PATCH',
                                                                  'PUT'):
            # Проверяем, что меняется только поле status
            if set(request.data.keys()) <= {'status'}:
                return True
        return False


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Комментарии может редактировать/удалять только автор, остальные читают.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
