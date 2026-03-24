from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
   

    path('about/', views.about, name='about'),   # About page
    path('team/', views.team, name='team'),      # Team page
    path('departments/', views.departments, name='departments'),
    path('course/', views.course, name='course'),# Course page
    path('events/', views.events, name='events'),# Events page
    path('contact/', views.contact, name='contact'), # Contact page
    path('register/', views.register, name="register"),

    path('login/', views.login_view, name='login'),  # <-- this name is 'login'
    path('logout/', views.logout_view, name='logout'),

    path('course/book/<int:course_id>/', views.book_course, name='book_course'),  # Book course URL
    

    path('my-orders/', views.my_orders, name='my_orders'),

    path('exam/<int:course_id>/', views.take_exam, name='take_exam'),
    path('exam-result/<int:course_id>/', views.exam_result, name='exam_result'),




   
]