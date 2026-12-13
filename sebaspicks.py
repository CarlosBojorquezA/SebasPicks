"""
SebasPicks - Recomendador de películas (Proyecto integrador, opción 1).
Interfaz inspirada en la estética de Letterboxd.

Ejecutar:        python sebaspicks.py
Autoprueba:      python sebaspicks.py --test
"""
import sys
import unicodedata
import tkinter as tk
from tkinter import ttk

# ---------- Paleta (inspirada en Letterboxd) ----------
FONDO = "#14181c"
PANEL = "#2c3440"
TEXTO = "#99aabb"
BLANCO = "#ffffff"
VERDE = "#00e054"
NARANJA = "#ff8000"
AZUL = "#40bcf4"

# ---------- Base de conocimiento ----------
# Calificación de 0 a 5 estrellas (aproximada); plataforma solo de referencia.
PELICULAS = [
    {"titulo": "The Shining", "anio": 1980, "generos": ["Terror", "Suspenso"], "rating": 4.3, "plataforma": "Max"},
    {"titulo": "Hereditary", "anio": 2018, "generos": ["Terror", "Drama"], "rating": 3.9, "plataforma": "Prime Video"},
    {"titulo": "Get Out", "anio": 2017, "generos": ["Terror", "Suspenso"], "rating": 4.1, "plataforma": "Netflix"},
    {"titulo": "Alien", "anio": 1979, "generos": ["Terror", "Ciencia ficción"], "rating": 4.2, "plataforma": "Disney+"},
    {"titulo": "It Follows", "anio": 2014, "generos": ["Terror"], "rating": 3.6, "plataforma": "MUBI"},
    {"titulo": "The Babadook", "anio": 2014, "generos": ["Terror", "Drama"], "rating": 3.5, "plataforma": "Prime Video"},
    {"titulo": "Nope", "anio": 2022, "generos": ["Terror", "Ciencia ficción"], "rating": 3.7, "plataforma": "Netflix"},
    {"titulo": "Superbad", "anio": 2007, "generos": ["Comedia"], "rating": 3.7, "plataforma": "Netflix"},
    {"titulo": "The Grand Budapest Hotel", "anio": 2014, "generos": ["Comedia", "Aventura"], "rating": 4.2, "plataforma": "Disney+"},
    {"titulo": "Hot Fuzz", "anio": 2007, "generos": ["Comedia", "Acción", "Crimen"], "rating": 4.0, "plataforma": "Prime Video"},
    {"titulo": "Barbie", "anio": 2023, "generos": ["Comedia", "Fantasía"], "rating": 3.8, "plataforma": "Max"},
    {"titulo": "Everything Everywhere All at Once", "anio": 2022, "generos": ["Ciencia ficción", "Comedia", "Acción"], "rating": 4.3, "plataforma": "Prime Video"},
    {"titulo": "Parasite", "anio": 2019, "generos": ["Drama", "Suspenso", "Comedia"], "rating": 4.5, "plataforma": "Max"},
    {"titulo": "Moonlight", "anio": 2016, "generos": ["Drama", "Romance"], "rating": 4.0, "plataforma": "Netflix"},
    {"titulo": "Whiplash", "anio": 2014, "generos": ["Drama"], "rating": 4.4, "plataforma": "Netflix"},
    {"titulo": "Aftersun", "anio": 2022, "generos": ["Drama"], "rating": 4.1, "plataforma": "MUBI"},
    {"titulo": "Past Lives", "anio": 2023, "generos": ["Drama", "Romance"], "rating": 4.1, "plataforma": "Max"},
    {"titulo": "Roma", "anio": 2018, "generos": ["Drama"], "rating": 3.9, "plataforma": "Netflix"},
    {"titulo": "Amores perros", "anio": 2000, "generos": ["Drama", "Crimen", "Suspenso"], "rating": 4.1, "plataforma": "Prime Video"},
    {"titulo": "Interstellar", "anio": 2014, "generos": ["Ciencia ficción", "Drama", "Aventura"], "rating": 4.4, "plataforma": "Prime Video"},
    {"titulo": "Blade Runner 2049", "anio": 2017, "generos": ["Ciencia ficción", "Suspenso"], "rating": 4.2, "plataforma": "Netflix"},
    {"titulo": "Dune: Part Two", "anio": 2024, "generos": ["Ciencia ficción", "Aventura", "Acción"], "rating": 4.4, "plataforma": "Max"},
    {"titulo": "Arrival", "anio": 2016, "generos": ["Ciencia ficción", "Drama"], "rating": 4.1, "plataforma": "Prime Video"},
    {"titulo": "Mad Max: Fury Road", "anio": 2015, "generos": ["Acción", "Aventura", "Ciencia ficción"], "rating": 4.2, "plataforma": "Max"},
    {"titulo": "John Wick", "anio": 2014, "generos": ["Acción", "Crimen"], "rating": 3.8, "plataforma": "Prime Video"},
    {"titulo": "Top Gun: Maverick", "anio": 2022, "generos": ["Acción", "Drama"], "rating": 4.0, "plataforma": "Paramount+"},
    {"titulo": "Spider-Man: Across the Spider-Verse", "anio": 2023, "generos": ["Animación", "Acción", "Aventura"], "rating": 4.5, "plataforma": "Netflix"},
    {"titulo": "Spirited Away", "anio": 2001, "generos": ["Animación", "Fantasía", "Aventura"], "rating": 4.5, "plataforma": "Netflix"},
    {"titulo": "Coco", "anio": 2017, "generos": ["Animación", "Fantasía", "Drama"], "rating": 4.1, "plataforma": "Disney+"},
    {"titulo": "Ratatouille", "anio": 2007, "generos": ["Animación", "Comedia"], "rating": 4.0, "plataforma": "Disney+"},
    {"titulo": "La La Land", "anio": 2016, "generos": ["Romance", "Drama"], "rating": 4.1, "plataforma": "Prime Video"},
    {"titulo": "Before Sunrise", "anio": 1995, "generos": ["Romance", "Drama"], "rating": 4.2, "plataforma": "Max"},
    {"titulo": "Pride & Prejudice", "anio": 2005, "generos": ["Romance", "Drama"], "rating": 4.1, "plataforma": "Netflix"},
    {"titulo": "Pulp Fiction", "anio": 1994, "generos": ["Crimen", "Suspenso"], "rating": 4.3, "plataforma": "Prime Video"},
    {"titulo": "The Godfather", "anio": 1972, "generos": ["Crimen", "Drama"], "rating": 4.5, "plataforma": "Paramount+"},
    {"titulo": "Se7en", "anio": 1995, "generos": ["Crimen", "Suspenso"], "rating": 4.3, "plataforma": "Max"},
    {"titulo": "El laberinto del fauno", "anio": 2006, "generos": ["Fantasía", "Drama"], "rating": 4.2, "plataforma": "Netflix"},
]

ORDENES = ["Mejor calificadas", "Peor calificadas", "Más recientes"]


# ---------- Lógica (reglas, búsqueda e IA) ----------
def estrellas(rating):
    """4.3 -> '★★★★' ; 3.5 -> '★★★½'"""
    completas = int(rating)
    media = "½" if rating - completas >= 0.5 else ""
    return "★" * completas + media


def obtener_generos(catalogo=PELICULAS):
    generos = set()
    for p in catalogo:
        for g in p["generos"]:
            generos.add(g)
    return sorted(generos)


def recomendar_por_genero(genero, rating_min=0.0, orden=ORDENES[0], catalogo=PELICULAS):
    """Filtra con reglas lógicas (género y calificación mínima) y ordena."""
    resultados = []
    for p in catalogo:
        if genero in p["generos"] and p["rating"] >= rating_min:
            resultados.append(p)
    if orden == "Más recientes":
        resultados.sort(key=lambda p: p["anio"], reverse=True)
    elif orden == "Peor calificadas":
        resultados.sort(key=lambda p: p["rating"])
    else:
        resultados.sort(key=lambda p: p["rating"], reverse=True)
    return resultados


def normalizar(texto):
    """Minúsculas y sin acentos, para que 'fauno' encuentre 'Fáuno'."""
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower().strip()


def buscar_titulo(texto, catalogo=PELICULAS):
    """Búsqueda lineal (secuencial) por coincidencia parcial del título."""
    consulta = normalizar(texto)
    if not consulta:
        return []
    resultados = []
    for p in catalogo:
        if consulta in normalizar(p["titulo"]):
            resultados.append(p)
    return resultados


def similitud(a, b):
    """Índice de Jaccard entre los géneros de dos películas (0 a 1)."""
    ga, gb = set(a["generos"]), set(b["generos"])
    return len(ga & gb) / len(ga | gb)


def recomendar_para_ti(favoritas, n=8, catalogo=PELICULAS):
    """
    Filtrado basado en contenido: puntúa cada película no vista según
    0.7 * (similitud con tu favorita más parecida) + 0.3 * (rating / 5).
    Regla: si no hay favoritas, recomienda lo mejor calificado.
    Devuelve lista de (pelicula, motivo).
    """
    favs = [p for p in catalogo if p["titulo"] in favoritas]
    if not favs:
        top = sorted(catalogo, key=lambda p: p["rating"], reverse=True)[:n]
        return [(p, "Popular en la comunidad") for p in top]

    candidatas = []
    for p in catalogo:
        if p["titulo"] in favoritas:
            continue
        mas_parecida = max(favs, key=lambda f: similitud(p, f))
        sim = similitud(p, mas_parecida)
        if sim == 0:
            continue
        puntaje = 0.7 * sim + 0.3 * p["rating"] / 5
        candidatas.append((puntaje, p, f"Porque te gustó {mas_parecida['titulo']}"))
    candidatas.sort(key=lambda c: c[0], reverse=True)
    return [(p, motivo) for _, p, motivo in candidatas[:n]]


# ---------- Interfaz gráfica ----------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SebasPicks · Recomendador de películas")
        self.geometry("900x600")
        self.minsize(760, 480)
        self.configure(bg=FONDO)
        self.favoritas = []  # títulos que el usuario marcó con ♥
        self.vista_actual = None
        self._estilos()

        # Encabezado
        top = tk.Frame(self, bg=FONDO)
        top.pack(fill="x", padx=28, pady=(20, 4))
        tk.Label(top, text="SebasPicks", font=("Georgia", 28, "bold"), fg=BLANCO, bg=FONDO).pack(side="left")
        tk.Label(top, text="Lleva el registro de lo que ves. Descubre qué ver después.",
                 font=("Segoe UI", 10), fg=TEXTO, bg=FONDO).pack(side="left", padx=14, pady=(12, 0))

        # Menú de opciones
        nav = tk.Frame(self, bg=FONDO)
        nav.pack(fill="x", padx=28, pady=(8, 0))
        self.botones_menu = {}
        opciones = [("Por género", self.vista_genero), ("Buscar", self.vista_buscar),
                    ("Para ti", self.vista_para_ti), ("Favoritas", self.vista_favoritas)]
        for nombre, accion in opciones:
            b = tk.Button(nav, text=nombre.upper(), command=accion, **self._boton_plano())
            b.pack(side="left", padx=(0, 18))
            self.botones_menu[nombre] = b
        tk.Button(nav, text="SALIR", command=self.destroy, **self._boton_plano()).pack(side="right")
        tk.Frame(self, bg=PANEL, height=1).pack(fill="x", padx=28, pady=10)

        # Zona de controles (cambia según la opción del menú)
        self.controles = tk.Frame(self, bg=FONDO)
        self.controles.pack(fill="x", padx=28)

        # Resultados
        marco = tk.Frame(self, bg=FONDO)
        marco.pack(fill="both", expand=True, padx=28, pady=12)
        columnas = {"titulo": ("Película", 280), "anio": ("Año", 60), "rating": ("Rating", 90),
                    "plataforma": ("Dónde verla", 110), "detalle": ("Detalle", 260)}
        self.tabla = ttk.Treeview(marco, columns=list(columnas), show="headings", selectmode="browse")
        for clave, (titulo, ancho) in columnas.items():
            self.tabla.heading(clave, text=titulo.upper(), anchor="w")
            self.tabla.column(clave, width=ancho, anchor="w", stretch=clave in ("titulo", "detalle"))
        self.tabla.tag_configure("fav", foreground=NARANJA)
        barra = ttk.Scrollbar(marco, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=barra.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        self.tabla.bind("<Double-1>", lambda e: self.alternar_favorita())

        # Pie: acciones y estado
        pie = tk.Frame(self, bg=FONDO)
        pie.pack(fill="x", padx=28, pady=(0, 18))
        tk.Button(pie, text="♥  ME GUSTA / QUITAR", command=self.alternar_favorita,
                  **self._boton_relleno(NARANJA)).pack(side="left")
        self.estado = tk.Label(pie, text="", font=("Segoe UI", 10), fg=TEXTO, bg=FONDO)
        self.estado.pack(side="left", padx=16)

        self.vista_genero()

    # --- estilos ---
    def _estilos(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=BLANCO,
                    rowheight=30, borderwidth=0, font=("Segoe UI", 10))
        s.map("Treeview", background=[("selected", "#456")], foreground=[("selected", BLANCO)])
        s.configure("Treeview.Heading", background=FONDO, foreground=TEXTO, relief="flat",
                    font=("Segoe UI", 9, "bold"), padding=(4, 6))
        s.map("Treeview.Heading", background=[("active", FONDO)])
        s.configure("TCombobox", fieldbackground=PANEL, background=PANEL, foreground=BLANCO,
                    arrowcolor=TEXTO, borderwidth=0)
        s.map("TCombobox", fieldbackground=[("readonly", PANEL)], foreground=[("readonly", BLANCO)],
              selectbackground=[("readonly", PANEL)], selectforeground=[("readonly", BLANCO)])
        s.configure("Vertical.TScrollbar", background=PANEL, troughcolor=FONDO, borderwidth=0, arrowcolor=TEXTO)
        self.option_add("*TCombobox*Listbox.background", PANEL)
        self.option_add("*TCombobox*Listbox.foreground", BLANCO)
        self.option_add("*TCombobox*Listbox.selectBackground", VERDE)

    def _boton_plano(self):
        return dict(bg=FONDO, fg=TEXTO, activebackground=FONDO, activeforeground=BLANCO,
                    relief="flat", bd=0, cursor="hand2", font=("Segoe UI", 10, "bold"))

    def _boton_relleno(self, color):
        return dict(bg=color, fg=BLANCO, activebackground=color, activeforeground=BLANCO,
                    relief="flat", bd=0, padx=14, pady=5, cursor="hand2", font=("Segoe UI", 9, "bold"))

    def _etiqueta(self, padre, texto):
        tk.Label(padre, text=texto.upper(), font=("Segoe UI", 8, "bold"), fg=TEXTO, bg=FONDO).pack(side="left", padx=(0, 6))

    # --- utilidades de vista ---
    def _abrir_vista(self, nombre):
        self.vista_actual = nombre
        for n, b in self.botones_menu.items():
            b.configure(fg=VERDE if n == nombre else TEXTO)
        for w in self.controles.winfo_children():
            w.destroy()

    def mostrar(self, filas, mensaje):
        """filas: lista de (pelicula, detalle)."""
        self.tabla.delete(*self.tabla.get_children())
        for p, detalle in filas:
            es_fav = p["titulo"] in self.favoritas
            titulo = ("♥ " if es_fav else "") + p["titulo"]
            self.tabla.insert("", "end", iid=p["titulo"], tags=("fav",) if es_fav else (),
                              values=(titulo, p["anio"], estrellas(p["rating"]), p["plataforma"], detalle))
        self.estado.configure(text=mensaje)

    def alternar_favorita(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            self.estado.configure(text="Selecciona una película primero.")
            return
        titulo = seleccion[0]
        if titulo in self.favoritas:
            self.favoritas.remove(titulo)
        else:
            self.favoritas.append(titulo)
        self.refrescar()

    def refrescar(self):
        {"Por género": self.buscar_genero, "Buscar": self.buscar,
         "Para ti": self.vista_para_ti, "Favoritas": self.vista_favoritas}[self.vista_actual]()

    # --- opción 1: por género ---
    def vista_genero(self):
        self._abrir_vista("Por género")
        self._etiqueta(self.controles, "Género")
        self.cmb_genero = ttk.Combobox(self.controles, values=obtener_generos(), state="readonly", width=16)
        self.cmb_genero.current(0)
        self.cmb_genero.pack(side="left", padx=(0, 18))
        self._etiqueta(self.controles, "Rating mínimo")
        self.spn_rating = tk.Spinbox(self.controles, from_=0, to=5, increment=0.5, format="%.1f", width=5,
                                     state="readonly", readonlybackground=PANEL, fg=BLANCO,
                                     buttonbackground=PANEL, relief="flat")
        self.spn_rating.pack(side="left", padx=(0, 18))
        self._etiqueta(self.controles, "Ordenar")
        self.cmb_orden = ttk.Combobox(self.controles, values=ORDENES, state="readonly", width=16)
        self.cmb_orden.current(0)
        self.cmb_orden.pack(side="left", padx=(0, 18))
        tk.Button(self.controles, text="RECOMENDAR", command=self.buscar_genero,
                  **self._boton_relleno(VERDE)).pack(side="left")
        self.buscar_genero()

    def buscar_genero(self):
        genero = self.cmb_genero.get()
        lista = recomendar_por_genero(genero, float(self.spn_rating.get()), self.cmb_orden.get())
        filas = [(p, ", ".join(p["generos"])) for p in lista]
        if filas:
            self.mostrar(filas, f"{len(filas)} películas de {genero.lower()} para ti.")
        else:
            self.mostrar([], "Ninguna película cumple esos filtros. Baja el rating mínimo.")

    # --- opción 2: buscar ---
    def vista_buscar(self):
        self._abrir_vista("Buscar")
        self._etiqueta(self.controles, "Título")
        self.txt_buscar = tk.Entry(self.controles, width=34, bg=PANEL, fg=BLANCO, insertbackground=BLANCO,
                                   relief="flat", font=("Segoe UI", 10))
        self.txt_buscar.pack(side="left", ipady=4, padx=(0, 18))
        self.txt_buscar.bind("<Return>", lambda e: self.buscar())
        self.txt_buscar.focus_set()
        tk.Button(self.controles, text="BUSCAR", command=self.buscar, **self._boton_relleno(AZUL)).pack(side="left")
        self.mostrar([], "Escribe parte del título y presiona Enter.")

    def buscar(self):
        texto = self.txt_buscar.get()
        lista = buscar_titulo(texto)
        if not texto.strip():
            self.mostrar([], "Escribe algo para buscar.")
        elif lista:
            self.mostrar([(p, ", ".join(p["generos"])) for p in lista], f"{len(lista)} resultado(s) para «{texto}».")
        else:
            self.mostrar([], f"No encontramos «{texto}» en el catálogo.")

    # --- opción 3: para ti (IA) ---
    def vista_para_ti(self):
        self._abrir_vista("Para ti")
        tk.Label(self.controles, text="Recomendaciones según las películas que marcaste con ♥ (similitud de géneros + rating).",
                 font=("Segoe UI", 10), fg=TEXTO, bg=FONDO).pack(side="left")
        filas = recomendar_para_ti(self.favoritas)
        if self.favoritas:
            self.mostrar(filas, "Elegidas para ti.")
        else:
            self.mostrar(filas, "Aún no tienes favoritas: te mostramos lo mejor calificado.")

    # --- opción 4: favoritas ---
    def vista_favoritas(self):
        self._abrir_vista("Favoritas")
        tk.Label(self.controles, text="Tus películas favoritas. Doble clic para quitar.",
                 font=("Segoe UI", 10), fg=TEXTO, bg=FONDO).pack(side="left")
        filas = [(p, ", ".join(p["generos"])) for p in PELICULAS if p["titulo"] in self.favoritas]
        self.mostrar(filas, f"{len(filas)} favorita(s)." if filas else "Aún no tienes favoritas. Dale ♥ a alguna película.")


# ---------- Autoprueba ----------
def prueba():
    assert estrellas(4.3) == "★★★★" and estrellas(3.5) == "★★★½"
    terror = recomendar_por_genero("Terror", 4.0)
    assert terror and all("Terror" in p["generos"] and p["rating"] >= 4.0 for p in terror)
    assert terror[0]["rating"] >= terror[-1]["rating"]
    assert recomendar_por_genero("Terror", 5.0) == []
    assert [p["titulo"] for p in buscar_titulo("LABERINTO")] == ["El laberinto del fauno"]
    assert buscar_titulo("   ") == []
    assert similitud(PELICULAS[0], PELICULAS[0]) == 1
    sin_favs = recomendar_para_ti([])
    assert sin_favs[0][1] == "Popular en la comunidad"
    recs = recomendar_para_ti(["Alien"])
    assert all(p["titulo"] != "Alien" for p, _ in recs)
    assert "Terror" in recs[0][0]["generos"] or "Ciencia ficción" in recs[0][0]["generos"]
    print("Autoprueba OK")


if __name__ == "__main__":
    if "--test" in sys.argv:
        prueba()
    else:
        App().mainloop()
