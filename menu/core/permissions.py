# from django.urls import resolve
# from rest_framework.permissions import BasePermission



# class CustomPermission(BasePermission):
#     def has_permission(self, request, view):
#         url_name = resolve(request.path).url_name
        
#         if request.user.is_superuser:
#             return True
        
#         group_permissions = {
#             "BioMedical Engineer": {
#                 'departments', 'department-create', 'department',
#                 'vendors', 'vendor-create', 'vendor',
#                 'equipments',  'equipment', 'equipment-create', 'equipment-update', 'equipment-delete',
#                 'breakdowns', 'breakdown',    'breakdown-create', 'breakdown-update', 'breakdown-delete',        
#                 'tasks', 'task', 'task-create', 'task-update', 'task-delete',
#                 'users',
#                 'analytics', 'feature',
#                 'manufacturer', 'model-number',
#                 'equipment-xl-file-upload',
#                 'equipment-xl-file-export',
#                 'department-xl-file-upload',
#                 'department-xl-file-export',
#                 'vendor-xl-file-upload',
#                 'vendor-xl-file-export',
#                 'lend-xl-file-export',
#                 'task-work-done-verify',
#                 'lend-returned',
#                 'pms', 'pm', 'pm-create',
#                 'feature', 'cms', 'config',
#             },
#             "Store": {
#                 'equipments',  'equipment', 'equipment-create', 'equipment-update', 'equipment-delete',
#                 'vendors', 'vendor-create', 'vendor',
#                 'departments',
#                 'analytics', 'feature',
#                 'manufacturer', 'model-number',
#                 'feature', 'cms', 'config',
#             },
#             "Technician": {
#                 'tasks', 'task', 'task-update',
#                 'breakdowns',
#                 'pms', 'pm', 'pm-create',
#                 'analytics', 'feature', 
#                 'feature', 'cms', 'config',
#             },
#             "Department Incharge": {
#                 'breakdowns', 'breakdown', 'breakdown-create', 'breakdown-update', 'breakdown-delete',
#                 'lends', 'lend', 'lend-create', 
#                 'equipments', 'equipment', 
#                 'departments', 'department',
#                 'users',
#                 'analytics', 'feature',
#                 'manufacturer', 'model-number',
#                 'vendors',
#                 'task-work-done-verify',
#                 'lend-returned',
#                 'feature', 'cms', 'config',
#             },
#             "Staff": {
#                 'breakdowns', 'breakdown-create', 'breakdown', 'breakdown-update', 'breakdown-delete', 
#                 'equipments', 'equipment',
#                 'analytics', 'feature',
#                 'task-work-done-verify',
#                 'lend-returned',
#                 'feature', 'cms', 'config',
#             }
#         }
#         if  request.user.groups.first() == None:
#             return False
            
#         user_group = request.user.groups.first().name
#         if user_group in group_permissions and url_name in group_permissions[user_group]:
#             return True
            
#         return False
        


        
        