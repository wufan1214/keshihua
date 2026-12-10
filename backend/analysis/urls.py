from django.urls import path
from . import views

urlpatterns = [
    path("overview/", views.overview, name="overview"),
    path("year_stat/", views.year_stat, name="year_stat"),
    path("type_stat/", views.type_stat, name="type_stat"),
    path("director_stat/", views.director_stat, name="director_stat"),
    path("comment_score/", views.comment_score, name="comment_score"),
    path("country_stat/", views.country_stat, name="country_stat"),
    path("score_range_stat/", views.score_range_stat, name="score_range_stat"),

]
