# SebasPicks

Recomendador de películas con interfaz inspirada en Letterboxd. Proyecto integrador de **Inteligencia Artificial** y **Tópicos Avanzados de Ingeniería de Software**.

## Qué hace

- **Por género**: filtra por género y rating mínimo, y ordena los resultados.
- **Buscar**: búsqueda lineal por título, sin distinguir mayúsculas ni acentos.
- **Para ti**: recomendación basada en contenido. Usa la similitud de Jaccard entre géneros y calcula `0.7 × similitud + 0.3 × rating/5`.
- **Favoritas**: marca películas con ♥ para personalizar las recomendaciones.

## Ejecutar

Requiere Python 3. Solo usa la biblioteca estándar.

```
python sebaspicks.py          # abre la app
python sebaspicks.py --test   # autoprueba
```

El catálogo de 37 películas viene incluido en el programa; no necesita internet.

## Archivos

- `sebaspicks.py`: programa completo (lógica + interfaz tkinter).
- `SebasPicks.psc`: diseño de los algoritmos en PSeInt.
