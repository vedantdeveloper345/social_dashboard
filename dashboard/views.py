from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Profile
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url='login')
def user_dashboard(request):
    # Simulated Twitter feed
    twitter_feed = [
        {"username": "elonmusk", "tweet": "Starship just launched! 🚀", "likes": 12000, "retweets": 2300},
        {"username": "tech_guru", "tweet": "AI is changing everything.", "likes": 5400, "retweets": 1200},
        {"username": "vedantdev", "tweet": "Building my Django dashboard project 💻", "likes": 150, "retweets": 20},
    ]

    # Simulated Instagram feed
    instagram_feed = [
        {"username": "naturelover", "image": "https://placekitten.com/200/200", "caption": "Morning vibes 🌅", "likes": 820},
        {"username": "foodie", "image": "https://placekitten.com/210/210", "caption": "Pasta perfection 🍝", "likes": 610},
        {"username": "vedantdev", "image": "https://placekitten.com/220/220", "caption": "Coding + Coffee ☕", "likes": 300},
    ]
    facebook_feed = [
  {"username": "techinsights", "post": "AI will revolutionize everything 🤖", "likes": 950, "comments": 80},
  {"username": "markzuckerberg", "post": "Excited about AI agents!", "likes": 1500, "comments": 220},
  {"username": "vedantdev", "post": "Proud to add Facebook feed to my project 🚀", "likes": 320, "comments": 40},
]

    # Analytics summary
    total_tweets = len(twitter_feed)
    total_instagram_posts = len(instagram_feed)
    total_facebook_posts = len(facebook_feed)
    total_likes, total_engagement = calculate_analytics(twitter_feed, instagram_feed, facebook_feed)


    context = {
        "twitter_feed": twitter_feed,
        "instagram_feed": instagram_feed,
        "facebook_feed": facebook_feed,
        "total_facebook_posts": total_facebook_posts,
        "total_tweets": total_tweets,
        "total_instagram_posts": total_instagram_posts,
        "total_likes": total_likes,
        "total_engagement": total_engagement,
    }


    return render(request, 'dashboard/dashboard.html', context)

def home(request):
    return render(request, 'dashboard/home.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm = request.POST['confirm_password']

        # basic validation
        if password != confirm:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        # create the user
        user = User.objects.create_user(username=username, password=password)
        user.save()

        messages.success(request, "Account created successfully! You can now log in.")
        return redirect('home')

    return render(request, 'dashboard/register.html')
  
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('login')
    return render(request, 'dashboard/login.html')



def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')

@login_required(login_url='login')
def edit_profile(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'dashboard/edit_profile.html', {'form': form})

@login_required(login_url='login')
def profile_view(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, 'dashboard/profile.html', {'profile': profile})
def calculate_analytics(twitter_feed, instagram_feed, facebook_feed):
    total_likes = (
        sum(t["likes"] for t in twitter_feed)
        + sum(i["likes"] for i in instagram_feed)
        + sum(f["likes"] for f in facebook_feed)
    )
    total_engagement = (
        total_likes
        + sum(t.get("retweets", 0) for t in twitter_feed)
        + sum(f.get("comments", 0) for f in facebook_feed)
    )
    return total_likes, total_engagement

