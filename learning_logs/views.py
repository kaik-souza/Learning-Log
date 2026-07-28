from django.shortcuts import render
from django.http import HttpResponseRedirect, Http404
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .models import Topic, Entry
from .forms import TopicForm, EntryForm

def index(request): 
    """Renderiza a página inicial pública da aplicação Learning Log."""
    return render(request, 'learning_logs/index.html')

@login_required
def topics(request):
    """Recupera e exibe a lista de todos os assuntos cadastrados pelo usuário autenticado."""
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """Exibe os detalhes de um assunto específico e todas as suas anotações associadas."""
    topic = Topic.objects.get(id=topic_id)

    # Regra de Segurança: Garante que um usuário não consiga ver assuntos de outras contas.
    if topic.owner != request.user:
        raise Http404

    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """Exibe o formulário de cadastro ou processa a criação de um novo assunto."""
    if request.method != 'POST':
        form = TopicForm()
    else:
        form = TopicForm(request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            # Regra de Negócio: Associa o novo assunto ao usuário autenticado antes de salvar.
            new_topic.owner = request.user
            new_topic.save()
            return HttpResponseRedirect(reverse('topics'))

    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """Exibe o formulário de cadastro ou processa a criação de uma nova entrada para um assunto."""
    topic = Topic.objects.get(id=topic_id)

    # Regra de Segurança: Impede a inserção de anotações em assuntos de outros usuários.
    if topic.owner != request.user:
        raise Http404
    
    if request.method != 'POST':
        form = EntryForm()
    else:
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return HttpResponseRedirect(reverse('topic', args=[topic_id]))

    context = {'form': form, 'topic': topic}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """Permite que um usuário edite uma de suas anotações existentes."""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic

    # Regra de Segurança: Impede a edição de anotações em assuntos de outros usuários.
    if topic.owner != request.user:
        raise Http404

    if request.method != 'POST':
        form = EntryForm(instance=entry)
    else:
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('topic', args=[topic.id]))

    context = {'form': form, 'topic': topic, 'entry': entry}
    return render(request, 'learning_logs/edit_entry.html', context)