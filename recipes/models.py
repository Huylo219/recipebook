from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Recipe(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Легкий'),
        ('medium', 'Средний'),
        ('hard', 'Сложный'),
    ]
    
    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    ingredients = models.TextField('Ингредиенты')
    instructions = models.TextField('Инструкция приготовления')
    cooking_time = models.IntegerField('Время приготовления (мин)')
    difficulty = models.CharField('Сложность', max_length=10, choices=DIFFICULTY_CHOICES)
    image_url = models.URLField('URL изображения', blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор', related_name='recipes')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)
    
    class Meta:
        verbose_name = 'Рецепт'
        verbose_name_plural = 'Рецепты'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('recipe_detail', args=[str(self.id)])
    
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return sum(review.rating for review in reviews) / len(reviews)
        return 0

class Review(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, verbose_name='Рецепт', related_name='reviews')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор', related_name='reviews')
    rating = models.IntegerField('Оценка', choices=RATING_CHOICES)
    comment = models.TextField('Комментарий')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
        unique_together = ['recipe', 'author']
    
    def __str__(self):
        return f"{self.author.username} - {self.recipe.title} - {self.rating}"