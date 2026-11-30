from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrTechnician(BasePermission):
    """
    Only Admin and Technician can load or unload pallets.
    """

    def has_permission(self, request, view):
        user = request.user

        return(
            user.is_authenticated
            and (user.is_superuser or user.role in ['admin', 'technician'])
        )
    
class IsAdminOrReadOnly(BasePermission):
    """
    Admin and Auditor can view data.
    Technician can also view data.
    Only Admin can perform other actions.
    """
    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False
        
        if request.method in SAFE_METHODS:
            return True
        
        return user.is_superuser or user.role == 'admin'
