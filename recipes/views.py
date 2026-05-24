from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q
from .models import Recipe, Review
from .forms import RecipeForm, ReviewForm

def home(request):
    recipes = Recipe.objects.all()[:9]
    popular_recipes = Recipe.objects.all().order_by('-reviews__rating')[:6]
    context = {
        'recipes': recipes,
        'popular_recipes': popular_recipes,
    }
    return render(request, 'recipes/home.html', context)

def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    reviews = recipe.reviews.all()
    user_review = None
    
    if request.user.is_authenticated:
        user_review = reviews.filter(author=request.user).first()
    
    if request.method == 'POST' and request.user.is_authenticated and not user_review:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.recipe = recipe
            review.author = request.user
            review.save()
            messages.success(request, 'Ваш отзыв успешно добавлен!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = ReviewForm()
    
    context = {
        'recipe': recipe,
        'reviews': reviews,
        'user_review': user_review,
        'form': form,
    }
    return render(request, 'recipes/recipe_detail.html', context)

@login_required
def add_recipe(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            messages.success(request, 'Рецепт успешно добавлен!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()
    
    return render(request, 'recipes/add_recipe.html', {'form': form})

@login_required
def my_recipes(request):
    recipes = Recipe.objects.filter(author=request.user)
    return render(request, 'recipes/my_recipes.html', {'recipes': recipes})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'recipes/register.html', {'form': form})