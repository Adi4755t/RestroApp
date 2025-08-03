from django.shortcuts import render,redirect
from . forms import Userregisterform,Userauthform
from django.shortcuts import get_object_or_404
from django.contrib.auth import login
from django.contrib.auth import logout
from .models import FoodItem,add_to_cart
from django.contrib.auth.decorators import login_required
# Create your views here.
def signup(request):
    if request.method == "POST":
        form = Userregisterform(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = Userregisterform()  # only create fresh form on GET
    return render(request, "rest_app/signup.html", {"form": form})
 
def login_view(request):
    if request.method == "POST":
        form = Userauthform(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = Userauthform()
    return render(request, 'registration/login.html', {'form': form})

@login_required
def all_list(request):
    categories = [choice[0] for choice in FoodItem.CATEGORY_CHOICES]
    categorized_items = {}
    
    # Get or create user profile
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    # Build context with points and badge
    context = {
        "points": profile.points,
        "badge": profile.badge,
        "categorized_items": {},
        "categories": categories,
    }

    for category in categories:
        items = FoodItem.objects.filter(category=category, available=True).order_by('-created_at')
        context["categorized_items"][category] = items

    return render(request, "rest_app/home.html", context)

@login_required
def add_to_cart_item(request,pk):
    item=get_object_or_404(FoodItem,pk=pk)
    items,created=add_to_cart.objects.get_or_create(user=request.user, item=item)
    if not created:
        items.quantity += 1 
        items.save()
    return redirect("add_cart_view")
@login_required
def add_cart_view(request):
    items=add_to_cart.objects.filter(user=request.user)
    return render(request,"rest_app/add_cart_view.html",{"items":items})
def remove_cart(request,pk):
    item=get_object_or_404(add_to_cart,pk=pk)
    item.delete()
    return redirect("add_cart_view")

def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def buy_now(request, pk):
    item = get_object_or_404(FoodItem, pk=pk)

    # Optional: Add to cart or record in orders for fun
    cart_item, created = add_to_cart.objects.get_or_create(user=request.user, item=item)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return render(request, "rest_app/buy_now.html", {"item": item})




def category_view(request, category_name):
    categories = [choice[0] for choice in FoodItem.CATEGORY_CHOICES]
    products = FoodItem.objects.filter(category=category_name, available=True)
    return render(request, 'rest_app/home.html', {
        'categories': categories,
        'products': products,
        'selected_category': category_name,
    })

from django.contrib import messages
from django.shortcuts import redirect

@login_required
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        # Optionally store in DB or send email
        messages.success(request, f"Thank you {name}, we will contact you soon.")
        return redirect('home')
    else:
        return redirect('home')


#chat bot code here :))))))))))))

import requests
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.conf import settings


import json
import requests
from django.shortcuts import render
from django.conf import settings
import os
from dotenv import load_dotenv

load_dotenv() 
 # Make sure your env is loaded

menu_data = [
    {"name": "Pizza Item 99", "category": "Pizza", "price": 343.0, "rating": 5.0, "tags": []},
    {"name": "Pizza Item 90", "category": "Pizza", "price": 160.0, "rating": 4.0, "tags": []},
    {"name": "Pizza Item 77", "category": "Pizza", "price": 176.0, "rating": 4.0, "tags": []},
    {"name": "Pizza Item 76", "category": "Pizza", "price": 369.0, "rating": 4.0, "tags": []},
    {"name": "Pizza Item 70", "category": "Pizza", "price": 188.0, "rating": 3.0, "tags": []},
    {"name": "Pizza Item 65", "category": "Pizza", "price": 238.0, "rating": 2.0, "tags": []},
    {"name": "Burger Item 92", "category": "Burger", "price": 185.0, "rating": 5.0, "tags": []},
    {"name": "Burger Item 82", "category": "Burger", "price": 135.0, "rating": 4.0, "tags": []},
    {"name": "Burger Item 79", "category": "Burger", "price": 166.0, "rating": 4.0, "tags": []},
    {"name": "Burger Item 75", "category": "Burger", "price": 251.0, "rating": 3.0, "tags": []},
    {"name": "Burger Item 64", "category": "Burger", "price": 193.0, "rating": 2.0, "tags": []},
    {"name": "Dessert Item 97", "category": "Dessert", "price": 128.0, "rating": 5.0, "tags": []},
    {"name": "Dessert Item 91", "category": "Dessert", "price": 110.0, "rating": 4.0, "tags": []},
    {"name": "Dessert Item 88", "category": "Dessert", "price": 195.0, "rating": 4.0, "tags": []},
    {"name": "Dessert Item 87", "category": "Dessert", "price": 102.0, "rating": 3.0, "tags": []},
    {"name": "Dessert Item 73", "category": "Dessert", "price": 141.0, "rating": 2.0, "tags": []},
    {"name": "Beverage Item 96", "category": "Beverage", "price": 146.0, "rating": 5.0, "tags": []},
    {"name": "Beverage Item 85", "category": "Beverage", "price": 105.0, "rating": 4.0, "tags": []},
    {"name": "Beverage Item 84", "category": "Beverage", "price": 153.0, "rating": 4.0, "tags": []},
    {"name": "Beverage Item 83", "category": "Beverage", "price": 119.0, "rating": 3.0, "tags": []},
    {"name": "Beverage Item 66", "category": "Beverage", "price": 118.0, "rating": 2.0, "tags": []},
    {"name": "Other Item 95", "category": "Other", "price": 146.0, "rating": 5.0, "tags": []},
    {"name": "Other Item 94", "category": "Other", "price": 104.0, "rating": 4.0, "tags": []},
    {"name": "Other Item 86", "category": "Other", "price": 154.0, "rating": 4.0, "tags": []},
    {"name": "Other Item 78", "category": "Other", "price": 109.0, "rating": 3.0, "tags": []},
    {"name": "Other Item 67", "category": "Other", "price": 122.0, "rating": 2.0, "tags": []},

    # Manually added custom items:
    {"name": "Vegan Coconut Ice Cream", "category": "Dessert", "price": 150, "rating": 4.8, "tags": ["vegan"]},
    {"name": "Spicy Paneer Pizza", "category": "Pizza", "price": 299, "rating": 4.6, "tags": ["spicy"]},
    {"name": "Vanilla Ice Cream", "category": "Dessert", "price": 120, "rating": 4.2, "tags": []},
    {"name": "Masala Fries", "category": "Snacks", "price": 80, "rating": 4.0, "tags": ["spicy"]}
]

@login_required
def restaurant_faq_chat(request):
    
    answer = None
    user_query = ""

    if request.method == "POST":
        user_query = request.POST.get("user_query", "").strip()

        if user_query:  # ✅ Only generate answer IF question is asked
            prompt = f"""
You are an assistant that helps answer food-related questions from customers.

Here is the full menu of the restaurant:
{json.dumps(menu_data, indent=2)}

User's question: {user_query}

Please respond in 3 to 5 short, clear bullet points. Each point must be on a separate line and begin with a dash (-). Keep the language simple and helpful.

Example format:
- [point 1]
- [point 2]
- [point 3] that means in a line to line way dont club points in single line and make sure each line is seperated i mean after one line write in bottom in another line and also keep in mind chips r not desserts.
"""

            try:
                response = requests.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {os.environ.get('GROQ_API_KEY')}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "llama3-8b-8192",
                        "messages": [{"role": "user", "content": prompt}]
                    }
                )

                answer = response.json()["choices"][0]["message"]["content"]

            except Exception as e:
                answer = "⚠️ Error while getting AI response."

    return render(request, "rest_app/faq_chat.html", {
        "answer": answer,
        "user_query": user_query
    })
# views.py
from django.http import JsonResponse
from .models import UserProfile
from django.contrib.auth.decorators import login_required

@login_required
def points_view(request):
    profile = UserProfile.objects.get(user=request.user)
    action = request.POST.get("action")
    item_name = request.POST.get("item_name")

    if action == "add_to_cart":
        profile.points += 5
    elif action == "buy_now":
        profile.points += 10

    if "spicy" in item_name.lower():
        profile.spicy_count += 1
        if profile.spicy_count >= 5:
            profile.badge = "🌶️ Spicy Lover"

    profile.save()

    return JsonResponse({
        "points": profile.points,
        "badge": profile.badge
    })


from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import UserProfile

@login_required
def profile_dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    context = {
        "username": request.user.username,
        "email": request.user.email,
        "points": profile.points,
        "badge": profile.badge,
        "spicy_count": profile.spicy_count,
    }

    return render(request, "rest_app/profile.html", context)
