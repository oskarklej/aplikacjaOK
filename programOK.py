import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import random

# =====================================
# KONFIGURACJA STRONY STREAMLIT
# =====================================
st.set_page_config(page_title="Świąteczny Generator", layout="centered")
st.title("Interaktywny Święty Mikołaj")

# Panel boczny do interakcji
st.sidebar.header("Ustawienia obrazka")

# Wybór koloru skóry
opcje_skory = {
    "Jasny różowy": "#ffcc99",
    "Ciepły beż": "#f5cdb4",
    "Oliwkowy": "#d8a070",
    "Brązowy": "#8d5524",
    "Ciemny brązowy": "#3c2f2f"
}
wybrany_kolor_skory_nazwa = st.sidebar.selectbox("Wybierz kolor skóry Mikołaja:", list(opcje_skory.keys()))
kolor_skory = opcje_skory[wybrany_kolor_skory_nazwa]

# Wybór liczby prezentów
liczba_prezentow = st.sidebar.slider("Liczba prezentów pod choinkami:", min_value=0, max_value=30, value=8)

# =====================================
# FUNKCJA RYSUJĄCA GWIAZDKĘ
# =====================================
def rysuj_gwiazdke(ax, x, y, rozmiar, kolor):
    punkty = [
        (x, y + rozmiar),
        (x + rozmiar * 0.25, y + rozmiar * 0.25),
        (x + rozmiar, y + rozmiar * 0.25),
        (x + rozmiar * 0.4, y - rozmiar * 0.2),
        (x + rozmiar * 0.6, y - rozmiar),
        (x, y - rozmiar * 0.4),
        (x - rozmiar * 0.6, y - rozmiar),
        (x - rozmiar * 0.4, y - rozmiar * 0.2),
        (x - rozmiar, y + rozmiar * 0.25),
        (x - rozmiar * 0.25, y + rozmiar * 0.25)
    ]
    ax.add_patch(Polygon(punkty, color=kolor))


# =====================================
# FUNKCJA RYSUJĄCA CHOINKĘ
# =====================================
def rysuj_choinke(ax, x, y, skala):
    # Pień drzewa
    ax.add_patch(Rectangle(
        (x - 0.15 * skala, y),
        0.3 * skala, 0.6 * skala,
        color='saddlebrown'
    ))

    # Trzy poziomy gałęzi
    for i in range(3):
        poziom = i * 0.65 * skala
        ax.add_patch(Polygon([
            (x, y + 2.8 * skala - poziom),
            (x - 0.8 * skala, y + 1.2 * skala - poziom),
            (x + 0.8 * skala, y + 1.2 * skala - poziom)
        ], color='forestgreen'))


# =====================================
# FUNKCJA RYSUJĄCA PŁATKI ŚNIEGU
# =====================================
def rysuj_snieg(ax, liczba):
    for i in range(liczba):
        x = random.uniform(-10, 10)
        y = random.uniform(-7, 9)
        rozmiar = random.uniform(0.03, 0.09)

        ax.add_patch(Circle(
            (x, y), rozmiar,
            color='white'
        ))


# =====================================
# GENEROWANIE OBRAZU
# =====================================
fig, ax = plt.subplots(figsize=(10, 10))

ax.set_xlim(-10, 10)
ax.set_ylim(-7, 9)
ax.set_aspect('equal')
ax.set_facecolor('#15395b')
fig.patch.set_facecolor('#15395b')
ax.axis('off')

# Śnieg na ziemi
ax.add_patch(Rectangle(
    (-10, -7), 20, 1.5,
    color='white'
))

# Gwiazdy na niebie
random.seed(42)  # Zapewnia stałe położenie gwiazd i choinek przy każdej zmianie parametrów
for i in range(25):
    gx = random.uniform(-9, 9)
    gy = random.uniform(3, 8)
    rysuj_gwiazdke(ax, gx, gy, 0.12, 'gold')

# Choinki po bokach
rysuj_choinke(ax, -8, -5.5, 1.2)
rysuj_choinke(ax, 8, -5.5, 1.2)
rysuj_choinke(ax, -6, -5.5, 0.8)
rysuj_choinke(ax, 6, -5.5, 0.8)

# Płatki śniegu
rysuj_snieg(ax, 120)


# =====================================
# RYSOWANIE WORKA PREZENTÓW
# =====================================

# Worek
ax.add_patch(Ellipse(
    (-4.5, -1.5), 3.5, 5,
    color='#8b4513'
))

# Górna część worka
ax.add_patch(Polygon([
    (-6, 0.5), (-5.5, 1.2),
    (-3.5, 1.2), (-3, 0.5),
    (-3.5, 0), (-5.5, 0)
], color='#a0522d'))

# Sznurek worka
ax.plot([-5.5, -4.5, -3.5],
        [1.2, 1.5, 1.2],
        color='gold', linewidth=4)

# Napis na worku
ax.text(-4.5, -1.5, 'PREZENTY',
        fontsize=11, color='gold',
        ha='center', fontweight='bold')


# =====================================
# RYSOWANIE MIKOŁAJA
# =====================================

# Nogi
ax.add_patch(Rectangle(
    (-1.8, -5), 1.1, 1.5,
    color='black'
))
ax.add_patch(Rectangle(
    (0.7, -5), 1.1, 1.5,
    color='black'
))

# Buty
ax.add_patch(Ellipse(
    (-1.2, -5), 1.8, 0.7,
    color='black'
))
ax.add_patch(Ellipse(
    (1.2, -5), 1.8, 0.7,
    color='black'
))

# Czerwony strój
ax.add_patch(Ellipse(
    (0, -2.7), 4.5, 4.5,
    color='red'
))

# Biały kołnierz
ax.add_patch(Polygon([
    (-1.5, -1), (0, -2),
    (1.5, -1), (0, -0.5)
], color='white'))

# Czarny pas
ax.add_patch(Rectangle(
    (-2.2, -3.2), 4.4, 0.5,
    color='black'
))

# Złota klamra
ax.add_patch(Rectangle(
    (-0.35, -3.2), 0.7, 0.5,
    color='gold'
))
ax.add_patch(Rectangle(
    (-0.2, -3.1), 0.4, 0.3,
    color='black'
))

# Guziki
for y_val in [-2, -2.7, -3.8]:
    ax.add_patch(Circle(
        (0, y_val), 0.12,
        color='gold'
    ))

# Ręce
ax.add_patch(Ellipse(
    (-2.1, -2), 1, 2.3,
    angle=35, color='red'
))
ax.add_patch(Ellipse(
    (2.1, -2), 1, 2.3,
    angle=-35, color='red'
))

# Białe mankiety
ax.add_patch(Circle((-2.5, -2.8), 0.4, color='white'))
ax.add_patch(Circle((2.5, -2.8), 0.4, color='white'))

# Dłonie (Używa wybranego koloru skóry)
ax.add_patch(Circle((-2.8, -2.8), 0.35, color=kolor_skory))
ax.add_patch(Circle((2.8, -2.8), 0.35, color=kolor_skory))


# =====================================
# TWARZ MIKOŁAJA
# =====================================

# Głowa (Używa wybranego koloru skóry)
ax.add_patch(Circle(
    (0, 1.2), 1.8,
    color=kolor_skory
))

# Uszy (Używa wybranego koloru skóry)
ax.add_patch(Circle((-1.7, 1.2), 0.35, color=kolor_skory))
ax.add_patch(Circle((1.7, 1.2), 0.35, color=kolor_skory))

# Oczy
ax.add_patch(Circle((-0.65, 1.6), 0.13, color='black'))
ax.add_patch(Circle((0.65, 1.6), 0.13, color='black'))

# Nos
ax.add_patch(Circle(
    (0, 1.1), 0.3,
    color='#e65c5c'
))

# Biała broda
ax.add_patch(Polygon([
    (-1.6, 0.6),
    (-1.8, -0.5),
    (-1.2, -1.3),
    (-0.6, -2),
    (0, -2.4),
    (0.6, -2),
    (1.2, -1.3),
    (1.8, -0.5),
    (1.6, 0.6),
    (0, 0.3)
], color='white'))

# Wąsy
ax.add_patch(Ellipse(
    (-0.6, 0.5), 1.2, 0.5,
    color='white'
))
ax.add_patch(Ellipse(
    (0.6, 0.5), 1.2, 0.5,
    color='white'
))

# Uśmiech
ax.plot([-0.35, 0, 0.35],
        [0.05, -0.15, 0.05],
        color='black', linewidth=2)


# =====================================
# CZERWONA CZAPKA MIKOŁAJA
# =====================================

# Czapka
ax.add_patch(Polygon([
    (-1.7, 2.5),
    (-1.2, 5.5),
    (0.5, 5.8),
    (1.7, 2.5)
], color='red'))

# Biały brzeg czapki
ax.add_patch(Ellipse(
    (0, 2.5), 3.8, 0.7,
    color='white'
))

# Pompon
ax.add_patch(Circle(
    (0.5, 5.8), 0.45,
    color='white'
))


# =====================================
# OZDOBY ŚWIĄTECZNE (PREZENTY)
# =====================================

kolory = ['red', 'blue', 'gold', 'purple']

# Do losowania pozycji prezentów używamy niezależnego generatora losowego,
# aby zachować ich stałość przy zmianie np. koloru skóry.
rand_prezenty = random.Random(100)

for i in range(liczba_prezentow):
    px = rand_prezenty.uniform(-8, 8)

    # Sprawdzenie czy nie nachodzi na Mikołaja
    if abs(px) > 3:
        wybrany_kolor = rand_prezenty.choice(kolory)

        ax.add_patch(Rectangle(
            (px, -5.5), 0.8, 0.7,
            color=wybrany_kolor
        ))

        # Wstążka prezentu
        ax.plot(
            [px + 0.4, px + 0.4],
            [-5.5, -4.8],
            color='gold',
            linewidth=2
        )


# =====================================
# TYTUŁ OBRAZKA
# =====================================

ax.text(
    0, 7.5,
    'WESOŁYCH ŚWIĄT!',
    fontsize=25,
    color='gold',
    ha='center',
    fontweight='bold'
)

ax.text(
    0, 6.8,
    'Święty Mikołaj',
    fontsize=17,
    color='white',
    ha='center'
)

# Wyświetlenie obrazka w aplikacji Streamlit
st.pyplot(fig)

# =====================================
# PLIK wymagania: requirements.txt
# =====================================
# Aby uruchomić aplikację w Streamlit Cloud lub lokalnie, 
# utwórz w repozytorium GitHub plik o nazwie 'requirements.txt' o zawartości:
# 
# streamlit
# matplotlib
