from django import forms
from .models import Topic, Entry

class TopicForm(forms.ModelForm):
    """Formulário para criação e edição de assuntos (Topics)."""
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': ''}

class EntryForm(forms.ModelForm):
    """Formulário para criação e edição de anotações (Entries)."""
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}