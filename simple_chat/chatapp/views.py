
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Message
from .forms import MessageForm

def register_page(request):
    """Handle user registration"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect('chat_page')
    else:
        form = UserCreationForm()
    return render(request, 'chatapp/register.html', {'form': form})

@login_required
def chat_page(request):
    """
    The main chat page.
    Shows all messages and handles new message submissions.
    """
    messages = Message.objects.all() 

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            
            new_message = form.save(commit=False)

            new_message.user = request.user 
            new_message.save()
        
            return redirect('chat_page')
    else:
        form = MessageForm() 
    context = {
        'messages': messages,
        'form': form
    }
    return render(request, 'chatapp/chat_page.html', context)