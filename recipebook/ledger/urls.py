from django.urls import path
from . import views

urlpatterns = [
    path('recipes/list', RecipeListView.as_view(), name = 'recipe_list'),
    path('recipe/<str:recipe_name>', RecipeDetailView.as_view(), name='recipe_detail'),
]
