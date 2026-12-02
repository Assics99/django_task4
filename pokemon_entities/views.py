from django.shortcuts import get_object_or_404, render
from django.utils.timezone import localtime
from .models import Pokemon, PokemonEntity


MOSCOW_CENTER = [55.751244, 37.618423]


def show_all_pokemons(request):
    now = localtime()
    active_entities = PokemonEntity.objects.filter(
        appeared_at__lte=now,
        disappeared_at__gte=now,
    )

    pokemon_markers = []
    for pokemon_entity in active_entities:
        img_url = (
            request.build_absolute_uri(pokemon_entity.pokemon.image.url)
            if pokemon_entity.pokemon.image
            else ''
        )
        pokemon_markers.append({
            'lat': pokemon_entity.lat,
            'lon': pokemon_entity.lon,
            'image_url': img_url,
        })

    pokemons_on_page = []
    for pokemon in Pokemon.objects.all():
        img_url = request.build_absolute_uri(pokemon.image.url) if pokemon.image else ''
        pokemons_on_page.append({
            'pokemon_id': pokemon.id,
            'img_url': img_url,
            'title_ru': pokemon.title,
        })

    return render(request, 'mainpage.html', context={
        'pokemons': pokemons_on_page,
        'pokemon_markers': pokemon_markers,
        'moscow_center': MOSCOW_CENTER,
    })


def show_pokemon(request, pokemon_id):
    pokemon = get_object_or_404(Pokemon, id=pokemon_id)
    now = localtime()
    active_entities = PokemonEntity.objects.filter(
        pokemon=pokemon,
        appeared_at__lte=now,
        disappeared_at__gte=now,
    )

    img_url = request.build_absolute_uri(pokemon.image.url) if pokemon.image else ''
    entities = []
    for entity in active_entities:
        entities.append({
            'lat': entity.lat,
            'lon': entity.lon,
        })

    requested_pokemon = {
        'pokemon_id': pokemon.id,
        'title_ru': pokemon.title,
        'title_en': pokemon.title_en,
        'title_jp': pokemon.title_jp,
        'img_url': img_url,
        'description': pokemon.description,
        'entities': entities,
    }

    if pokemon.previous_evolution:
        prev_img_url = (
            request.build_absolute_uri(pokemon.previous_evolution.image.url)
            if pokemon.previous_evolution.image
            else ''
        )
        requested_pokemon['previous_evolution'] = {
            'pokemon_id': pokemon.previous_evolution.id,
            'title_ru': pokemon.previous_evolution.title,
            'img_url': prev_img_url,
        }

    next_evolution = pokemon.next_evolutions.first()
    if next_evolution:
        next_img_url = (
            request.build_absolute_uri(next_evolution.image.url)
            if next_evolution.image
            else ''
        )
        requested_pokemon['next_evolution'] = {
            'pokemon_id': next_evolution.id,
            'title_ru': next_evolution.title,
            'img_url': next_img_url,
        }

    return render(request, 'pokemon.html', context={
        'pokemon': requested_pokemon,
        'moscow_center': MOSCOW_CENTER,
    })