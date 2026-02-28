from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import login, logout, authenticate
from django.http import HttpResponseForbidden
from django.contrib.auth.models import User, Group
from django.db import IntegrityError

def index(request):
    template = 'mainapp/index.html'
    context = {}
    return render(request, template, context)


@login_required(login_url='/')
def protected(request):
    template = 'mainapp/protected.html'
    context = {}
    return render(request, template, context)


@csrf_exempt
def login_view(request):
    if request.method == 'GET':
        if request.user.is_authenticated == False:
            template = 'mainapp/login.html'
            context = {}
            return render(request, template, context)
        else:
            return redirect('/protected/')
    elif request.method == 'POST':
        username = request.POST.get('login')
        password = request.POST.get('password')
        user = authenticate(request, username=username,
                            password=password)
        if user is not None:
            login(request, user)
            return redirect('/protected/')
        else:
            return redirect('/login/?auth=wrong')
    else:
        return HttpResponseForbidden()

def logout_view(request):
    logout(request)
    return redirect('/')


def register(request):
    if request.method == 'GET':
        template = 'mainapp/register.html'
        context = {}
        return render(request, template, context)
    elif request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        password = request.POST.get('password') or ''
        password_confirm = request.POST.get('password_confirm') or ''

        if password != password_confirm:
            return redirect('/register/?password=error')

        if User.objects.filter(username=username).exists():
            return redirect('/register/?username=exists')

        try:
            User.objects.create_user(
                username=username,
                password=password,
            )
        except IntegrityError:
            return redirect('/register/?username=exists')

        return redirect('/')
    else:
        return HttpResponseForbidden()

@login_required(login_url='/')
def protected_1(request):
    if 1 in [group.id for group in request.user.groups.all()]:
        template = 'mainapp/protected_1.html'
        context = {}
        return render(request, template, context)
    else:
        return redirect('/forbidden/')

@login_required(login_url='/')
@permission_required('mainapp.protected_2_access', login_url='/forbidden/')
def protected_2(request):
    template = 'mainapp/protected_2.html'
    context = {}
    return render(request, template, context)

@login_required(login_url='/')
def protected_3(request):
    template = 'mainapp/protected_3.html'
    context = {
        'user_groups': [g.id for g in request.user.groups.all()],
    }
    return render(request, template, context)

def forbidden(request):
    template = 'mainapp/forbidden.html'
    context = {}
    return render(request, template, context)