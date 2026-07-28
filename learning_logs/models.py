from django.db import models
from django.contrib.auth.models import User

class Topic(models.Model):
    """Representa um assunto de interesse que o usuário está estudando."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """Retorna o título do assunto como representação em string do objeto."""
        return self.text
    
class Entry(models.Model):
    """Representa anotações detalhadas e tópicos específicos aprendidos dentro de um assunto."""
    # Regra de Negócio: Se um assunto (Topic) for excluído, todas as entradas (Entry) vinculadas serão removidas em cascata.
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'
    
    def __str__(self):
        """Retorna uma prévia de 50 caracteres da anotação."""
        return f"{self.text[:50]}..." if len(self.text) > 50 else self.text


    

