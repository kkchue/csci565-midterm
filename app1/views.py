from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect, render

from app1.forms import JoinForm, LoginForm, MoveForm
from app1.models import Board

INITIAL_BOARD = {
    'a8': '♜', 'b8': '♞', 'c8': '♝', 'd8': '♛', 'e8': '♚', 'f8': '♝', 'g8': '♞', 'h8': '♜',
    'a7': '♟', 'b7': '♟', 'c7': '♟', 'd7': '♟', 'e7': '♟', 'f7': '♟', 'g7': '♟', 'h7': '♟',
    'a6': '',  'b6': '',  'c6': '',  'd6': '',  'e6': '',  'f6': '',  'g6': '',  'h6': '',
    'a5': '',  'b5': '',  'c5': '',  'd5': '',  'e5': '',  'f5': '',  'g5': '',  'h5': '',
    'a4': '',  'b4': '',  'c4': '',  'd4': '',  'e4': '',  'f4': '',  'g4': '',  'h4': '',
    'a3': '',  'b3': '',  'c3': '',  'd3': '',  'e3': '',  'f3': '',  'g3': '',  'h3': '',
    'a2': '♙', 'b2': '♙', 'c2': '♙', 'd2': '♙', 'e2': '♙', 'f2': '♙', 'g2': '♙', 'h2': '♙',
    'a1': '♖', 'b1': '♘', 'c1': '♗', 'd1': '♕', 'e1': '♔', 'f1': '♗', 'g1': '♘', 'h1': '♖',
}
FILES = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
RANKS = ['8', '7', '6', '5', '4', '3', '2', '1']


@login_required(login_url='/login/')
def home(request):
    page_data = {'rows': [], 'move_form': MoveForm()}

    if Board.objects.filter(user=request.user).count() == 0 or (request.method == 'POST' and 'new_game' in request.POST):
        new_game(request)
    elif request.method == 'POST':
        move_form = MoveForm(request.POST)
        if move_form.is_valid():
            source = move_form.cleaned_data['source']
            destination = move_form.cleaned_data['destination']
            source_record = Board.objects.get(user=request.user, location=source)
            if source_record.piece == '':
                move_form.add_error('source', f'No piece exists at {source}.')
                page_data['move_form'] = move_form
            else:
                destination_record = Board.objects.get(user=request.user, location=destination)
                destination_record.piece = source_record.piece
                source_record.piece = ''
                source_record.save()
                destination_record.save()
                return redirect('/')
        else:
            page_data['move_form'] = move_form

    for rank in RANKS:
        row_data = {'rank': rank, 'cells': []}
        for file in FILES:
            square = f'{file}{rank}'
            record = Board.objects.get(user=request.user, location=square)
            row_data['cells'].append({'location': square, 'piece': record.piece})
        page_data['rows'].append(row_data)

    return render(request, 'app1/home.html', page_data)


def history(request):
    return render(request, 'app1/history.html')


def rules(request):
    return render(request, 'app1/rules.html')


def about(request):
    return render(request, 'app1/about.html')


def new_game(request):
    Board.objects.filter(user=request.user).delete()
    for location, piece in INITIAL_BOARD.items():
        Board(user=request.user, location=location, piece=piece).save()


def join(request):
    if request.method == 'POST':
        join_form = JoinForm(request.POST)
        if join_form.is_valid():
            user = join_form.save(commit=False)
            user.set_password(join_form.cleaned_data['password'])
            user.save()
            return redirect('/')
        return render(request, 'app1/join.html', {'join_form': join_form})
    return render(request, 'app1/join.html', {'join_form': JoinForm()})


def user_login(request):
    if request.method == 'POST':
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            username = login_form.cleaned_data['username']
            password = login_form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user:
                if user.is_active:
                    login(request, user)
                    return redirect('/')
                return HttpResponse('Your account is not active.')
        return render(request, 'app1/login.html', {'login_form': login_form, 'login_failed': True})
    return render(request, 'app1/login.html', {'login_form': LoginForm()})


@login_required(login_url='/login/')
def user_logout(request):
    logout(request)
    return redirect('/')
