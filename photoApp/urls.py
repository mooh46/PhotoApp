from django.urls import path
from . import views


urlpatterns = [
path('',views.log_in,name='login'),
path('register',views.register,name='register'),
path('feed',views.feed,name='feed'),
path('logout',views.log_out,name='logout'),
path('new_post',views.new_post,name='new_post'),
path('profile/<int:user_id>',views.profile,name='profile'),
path('post/<int:post_id>', views.post,name='post'),
path('comments/<int:post_id>', views.comments,name='comments'),
path('delete/<int:pst_id>',views.delete_view,name='delete_post'),
path('bookmark/<int:pst_id>',views.bookmark,name='bookmark'),
path('bookmarked_posts/<int:user_id>',views.bookmark_page,name='bookmarked_posts'),
path('like/<int:post_id>/', views.like, name='like'),
path('follow/<int:user_id>/', views.toggle_follow, name='toggle_follow'),

]