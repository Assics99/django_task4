from django.db import models


class Pokemon(models.Model):
    title = models.CharField('название', max_length=200)
    title_en = models.CharField('название на английском', max_length=200, blank=True)
    title_jp = models.CharField('название на японском', max_length=200, blank=True)
    image = models.ImageField('изображение', blank=True)
    description = models.TextField('описание', blank=True)
    previous_evolution = models.ForeignKey(
        'self',
        verbose_name='из кого эволюционировал',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='next_evolutions',
    )

    def __str__(self):
        return self.title


class PokemonEntity(models.Model):
    pokemon = models.ForeignKey(
        Pokemon,
        verbose_name='покемон',
        on_delete=models.CASCADE,
        related_name='entities',
    )
    lat = models.FloatField('широта')
    lon = models.FloatField('долгота')
    appeared_at = models.DateTimeField('время появления', null=True, blank=True)
    disappeared_at = models.DateTimeField('время исчезновения', null=True, blank=True)
    level = models.IntegerField('уровень', null=True, blank=True)
    health = models.IntegerField('здоровье', null=True, blank=True)
    strength = models.IntegerField('атака', null=True, blank=True)
    defence = models.IntegerField('защита', null=True, blank=True)
    stamina = models.IntegerField('выносливость', null=True, blank=True)

    def __str__(self):
        return f'{self.pokemon.title} ({self.lat}, {self.lon})'
