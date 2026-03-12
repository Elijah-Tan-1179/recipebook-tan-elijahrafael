from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    bio = models.TextField()

    class Meta:
        verbose_name_plural = "profiles"


class Ingredient(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"

    def get_absolute_url(self):
        return reverse('ingredient_detail', args=[str(self.pk)])

    class Meta:
        verbose_name_plural = "ingredients"


class Recipe(models.Model):
    name = models.CharField(max_length=100)
    author = models.ForeignKey(Profile,
                               on_delete=models.SET_NULL,
                               null=True,
                               related_name="recipes")
    created_on = models.DateTimeField(auto_now=False, auto_now_add=True)
    update_on = models.DateTimeField(auto_now=True, auto_now_add=False)

    def __str__(self):
        return f"{self.name}"

    def get_absolute_url(self):
        return reverse('recipe_detail', args=[str(self.pk)])

    class Meta:
        verbose_name_plural = "recipes"


class RecipeIngredients(models.Model):
    quantity = models.CharField(max_length=100)
    ingredient = models.ForeignKey(Ingredient,
                                   on_delete=models.CASCADE,
                                   related_name='recipe')
    recipe = models.ForeignKey(Recipe,
                               on_delete=models.CASCADE,
                               related_name='ingredients')

    class Meta:
        verbose_name_plural = "recipeIngredients"


class RecipeImage(models.Model):
    image = models.ImageField(upload_to='images/', null=False)
    description = models.CharField(max_length=255)
    recipe = models.ForeignKey(Recipe,
                               on_delete=models.CASCADE,
                               related_name='images')
    
    class Meta:
        verbose_name_plural = "recipeImages"
