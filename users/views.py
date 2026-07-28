from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import logout, login, authenticate
from django.contrib.auth.forms import UserCreationForm

def logout_view(request):
    """Realiza o logout do usuário ativo e redireciona para a página inicial pública."""
    logout(request)
    return HttpResponseRedirect(reverse('index'))

def register(request):
    """Processa o cadastro de novos usuários ou exibe o formulário de registro em branco."""
    # Redireciona para a página inicial caso o usuário já esteja logado.
    if request.user.is_authenticated:
        return HttpResponseRedirect(reverse('index'))
    
    if request.method != 'POST':
        form = UserCreationForm()
    else:
        form = UserCreationForm(data=request.POST)
        if form.is_valid():
            new_user = form.save()
            
            # Autentica e inicia a sessão do usuário recém-cadastrado.
            # Nota: UserCreationForm do Django lida de forma segura com o hash da senha no banco.
            authenticated_user = authenticate(
                username=new_user.username, 
                password=request.POST['password1']
            )
            login(request, authenticated_user)
            return HttpResponseRedirect(reverse('index'))

    context = {'form': form}
    return render(request, 'users/register.html', context)