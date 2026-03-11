from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})
from django.shortcuts import get_object_or_404
from .models import FriendRequest, User
from django.contrib.auth.decorators import login_required


@login_required
def send_friend_request(request, user_id):
    receiver = get_object_or_404(User, id=user_id)

    FriendRequest.objects.create(
        sender=request.user,
        receiver=receiver
    )

    return redirect('/')
from django.db.models import Q
from .models import User

def search_users(request):
    query = request.GET.get('q')
    results = []

    if query:
        results = User.objects.filter(username__icontains=query)

    return render(request, 'search.html', {'results': results})
