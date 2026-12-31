from django.urls import path
from . import views
from django.views.generic import RedirectView

urlpatterns = [
    path('', views.home, name='home'),
    path('records/', views.records, name='records'),
    path('leaderboard/', RedirectView.as_view(pattern_name='records')),
    path('select_game/', views.select_game, name='select_game'),
    path('animal_hangman/', views.animal_hangman, name='animal_hangman'),
    path('african_president/', views.african_president, name='african_president'),
    path('hammy_racing/', views.hammy_racing, name='hammy_racing'),
    path('hammy_stop/', views.hammy_stop, name='hammy_stop'),
    path('cat_owner/', views.cat_owner, name='cat_owner'),
    path('bust_a_nut/', views.bust_a_nut, name='bust_a_nut'),
    path('block_by_block/', views.block_by_block, name='block_by_block'),
    path('prefecture_perfect/', views.prefecture_perfect, name='prefecture_perfect'),
]
