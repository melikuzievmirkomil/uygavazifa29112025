from django.urls import path
from . import views
urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('otm/<int:otm_id>/', views.otm_detail, name='otm'),
    path('guruh/<int:guruh_id>/', views.guruh_detail, name='guruh'),
    path('student/<int:student_id>/', views.student_detail, name='student'),
    # Add
    path('add-otm/', views.add_otm, name='add_otm'),
    path('add-guruh/', views.add_guruh, name='add_guruh'),
    path('add-student/', views.add_student, name='add_student'),
    # Update
    path('otm/<int:otm_id>/edit/', views.update_otm, name='update_otm'),
    path('guruh/<int:guruh_id>/edit/', views.update_guruh, name='update_guruh'),
    path('student/<int:student_id>/edit/', views.update_student, name='update_student'),
    # Delete
    path('otm/<int:otm_id>/delete/', views.delete_otm, name='delete_otm'),
    path('guruh/<int:guruh_id>/delete/', views.delete_guruh, name='delete_guruh'),
    path('student/<int:student_id>/delete/', views.delete_student, name='delete_student'),
]
