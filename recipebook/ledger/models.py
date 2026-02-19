from django.db import models

# Create your models here.
class Ingredient(models.Model):
    name = models.CharField(max_length=None)

class Recipe(models.Model):
    name = models.CharField(max_length=None)

class RecipeIngredients(models.Model):
    quantity = modelsDecimalField(max_digits=None, decimal_places=1)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE, related_name='recipe')
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')
