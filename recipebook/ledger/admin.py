from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Ingredient, Recipe, RecipeIngredients, RecipeImage, Profile


class IngredientAdmin(admin.ModelAdmin):
    model = Ingredient


class RecipeImageAdmin(admin.ModelAdmin):
    model = RecipeImage


class RecipeImageInline(admin.TabularInline):
    model = RecipeImage
    extra = 1


class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inlines = [RecipeImageInline,]


class RecipeIngredientsAdmin(admin.ModelAdmin):
    model = RecipeIngredients


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False


class UserAdmin(BaseUserAdmin):
    inlines = [ProfileInline,]


admin.site.register(Ingredient, IngredientAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(RecipeIngredients, RecipeIngredientsAdmin)
admin.site.register(RecipeImage, RecipeImageAdmin)
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
