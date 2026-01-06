import uuid #Gerar nomnes de files aleatorios para evitar files com mesmo nome susbtituia files ja existentes

from django.db import models
from stdimage import StdImageField


def get_file_path (_instance, filename):
    extensao = filename.split('.')[-1]
    filename = f'{uuid.uuid4()}.{extensao}'
    return filename

class Base (models.Model):
    criado = models.DateTimeField('Criação', auto_now_add=True)
    modificado = models.DateTimeField('Atualização', auto_now=True)
    ativo = models.BooleanField('Ativo ?', default=True)

    class Meta:
        abstract = True

class Servico (Base):
    ICONE_CHOICES = (('lni-cog', 'Engrenagem'),
                     ('lni-stats-up', 'Grafico'),
                     ('lni-users', 'Utilizador'),
                     ('lni-layers', 'Design'),
                     ('lni-mobile', 'Mobile'),
                     ('lni-rocket', 'Foguete'),)

    servico = models.CharField('Serviço', max_length=100)
    descricao = models.TextField('Descrição', max_length=200)
    icone = models.CharField('Icone', max_length=12, choices=ICONE_CHOICES)

    class Meta:
        verbose_name = 'Serviço'
        verbose_name_plural = 'Serviços'

    def __str__(self):
        return self.servico

class Cargo (Base):
    cargo = models.CharField('Cargo', max_length=100)

    class Meta:
        verbose_name = 'Cargo'
        verbose_name_plural = 'Cargos'

    def __str__(self):
        return self.cargo

class Funcionario (Base):
    nome = models.CharField('Nome', max_length=100)
    cargo = models.ForeignKey('core.Cargo', verbose_name='Cargo', on_delete=models.CASCADE)
    bio = models.TextField('Bio', max_length=200)

    #Prof Geek usaou thumb em vez de thumbnail, nao faz mal, apenas nomes para criar variations.
    imagem = StdImageField('Imagem', upload_to=get_file_path,
                           variations={'thumbnail': {'width': 480, 'height': 480,  'crop': True}})
    facebook = models.CharField('Facebook', max_length=100, default='#')
    twitter = models.CharField('Twitter', max_length=100, default='#')
    instagram = models.CharField('Instagram', max_length=100, default='#')

    class Meta:
        verbose_name = 'Funcionário'
        verbose_name_plural = 'Funcionários'

    def __str__(self):
        return self.nome

class Recurso(Base):
    ICONE_CHOICES = (('lni-rocket', 'Foguete'),
                     ('lni-laptop-phone', 'PC & Mobile'),
                     ('lni-cog', 'Engrenagem'),
                     ('lni-layers', 'Design'),
                     ('lni-leaf', 'Folha Planta'),)

    nome = models.CharField('Recurso', max_length=100)
    icone = models.CharField('Ícone', max_length=100, choices=ICONE_CHOICES)
    descricao = models.TextField('Descrição', max_length=200)

    class Meta:
        verbose_name = 'Recurso'
        verbose_name_plural = 'Recursos'

    def __str__(self):
        return self.nome






