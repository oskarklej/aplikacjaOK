import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import random

# =====================================
# KONFIGURACJA STREAMLIT
# =====================================

st.set_page_config(
    page_title="Świąteczny Mikołaj",
    page_icon="🎅",
    layout="wide"
)

st.title("🎅 Świąteczny Mikołaj")
st.write("Stwórz własną świąteczną ilustrację!")

# =====================================
# PANEL USTAWIEŃ
# =====================================

st.sidebar.header("🎨 Personalizacja")

kolory_skory = {
    "Jasna": "#ffcc99",
    "Brzoskwiniowa": "#f1b58b",
    "Średnia": "#c68642",
    "Oliwkowa": "#a66b45",
    "Ciemna": "#704214",
    "Bardzo ciemna": "#4b2e1f"
}

wybor_skory = st.sidebar.selectbox(
    "Kolor skóry Mikołaja",
    list(kolory_skory.keys())
)

kolor_skory = kolory_skory[wybor_skory]

liczba_prezentow = st.sidebar.slider(
    "Liczba prezentów",
    min_value=0,
    max_value=30,
    value=8
)

kolor_stroju = st.sidebar.color_picker(
    "Kolor stroju",
    "#ff0000"
)

kolor_tla = st.sidebar.color_picker(
    "Kolor nieba",
    "#15395b"
)

ilosc_sniegu = st.sidebar.slider(
    "Ilość płatków śniegu",
    min_value=0,
    max_value=300,
    value=120
)

ziarno = st.sidebar.number_input(
    "Ziarno losowości",
    min_value=0,
    max_value=99999,
    value=42
)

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
    ax.add_patch(Rectangle(
        (x - 0.15 * skala, y),
        0.3 * skala,
        0.6 * skala,
        color="saddlebrown"
    ))

    for i in range(3):
        poziom = i * 0.65 * skala

        ax.add_patch(Polygon([
            (x, y + 2.8 * skala - poziom),
            (x - 0.8 * skala, y + 1.2 * skala - poziom),
            (x + 0.8 * skala, y + 1.2 * skala - poziom)
        ], color="forestgreen"))


# =====================================
# FUNKCJA RYSUJĄCA ŚNIEG
# =====================================

def rysuj_snieg(ax, liczba):
    for _ in range(liczba):
        x = random.uniform(-10, 10)
        y = random.uniform(-7, 9)
        rozmiar = random.uniform(0.03, 0.09)

        ax.add_patch(Circle(
            (x, y),
            rozmiar,
            color="white"
        ))


# =====================================
# FUNKCJA GŁÓWNA RYSOWANIA
# =====================================

def generuj_mikolaja(
    kolor_skory,
    liczba_prezentow,
    kolor_stroju,
    kolor_tla,
    ilosc_sniegu,
    ziarno
):

    random.seed(ziarno)

    fig, ax = plt.subplots(figsize=(10, 10))

    ax.set_xlim(-10, 10)
    ax.set_ylim(-7, 9)
    ax.set_aspect("equal")
    ax.set_facecolor(kolor_tla)

    fig.patch.set_facecolor(kolor_tla)
    ax.axis("off")

    # =====================================
    # TŁO
    # =====================================

    ax.add_patch(Rectangle(
        (-10, -7),
        20,
        1.5,
        color="white"
    ))

    # Gwiazdy
    for _ in range(25):
        x = random.uniform(-9, 9)
        y = random.uniform(3, 8)

        rysuj_gwiazdke(
            ax, x, y, 0.12, "gold"
        )

    # Choinki
    rysuj_choinke(ax, -8, -5.5, 1.2)
    rysuj_choinke(ax, 8, -5.5, 1.2)
    rysuj_choinke(ax, -6, -5.5, 0.8)
    rysuj_choinke(ax, 6, -5.5, 0.8)

    # Śnieg
    rysuj_snieg(ax, ilosc_sniegu)

    # =====================================
    # WOREK PREZENTÓW
    # =====================================

    ax.add_patch(Ellipse(
        (-4.5, -1.5),
        3.5,
        5,
        color="#8b4513"
    ))

    ax.add_patch(Polygon([
        (-6, 0.5),
        (-5.5, 1.2),
        (-3.5, 1.2),
        (-3, 0.5),
        (-3.5, 0),
        (-5.5, 0)
    ], color="#a0522d"))

    ax.plot(
        [-5.5, -4.5, -3.5],
        [1.2, 1.5, 1.2],
        color="gold",
        linewidth=4
    )

    ax.text(
        -4.5, -1.5,
        "PREZENTY",
        fontsize=11,
        color="gold",
        ha="center",
        fontweight="bold"
    )

    # =====================================
    # NOGI I BUTY
    # =====================================

    ax.add_patch(Rectangle(
        (-1.8, -5), 1.1, 1.5, color="black"
    ))

    ax.add_patch(Rectangle(
        (0.7, -5), 1.1, 1.5, color="black"
    ))

    ax.add_patch(Ellipse(
        (-1.2, -5), 1.8, 0.7, color="black"
    ))

    ax.add_patch(Ellipse(
        (1.2, -5), 1.8, 0.7, color="black"
    ))

    # =====================================
    # STRÓJ
    # =====================================

    ax.add_patch(Ellipse(
        (0, -2.7),
        4.5,
        4.5,
        color=kolor_stroju
    ))

    ax.add_patch(Polygon([
        (-1.5, -1),
        (0, -2),
        (1.5, -1),
        (0, -0.5)
    ], color="white"))

    ax.add_patch(Rectangle(
        (-2.2, -3.2),
        4.4,
        0.5,
        color="black"
    ))

    ax.add_patch(Rectangle(
        (-0.35, -3.2),
        0.7,
        0.5,
        color="gold"
    ))

    ax.add_patch(Rectangle(
        (-0.2, -3.1),
        0.4,
        0.3,
        color="black"
    ))

    # Guziki
    for y in [-2, -2.7, -3.8]:
        ax.add_patch(Circle(
            (0, y), 0.12, color="gold"
        ))

    # =====================================
    # RĘCE
    # =====================================

    ax.add_patch(Ellipse(
        (-2.1, -2),
        1, 2.3,
        angle=35,
        color=kolor_stroju
    ))

    ax.add_patch(Ellipse(
        (2.1, -2),
        1, 2.3,
        angle=-35,
        color=kolor_stroju
    ))

    # Mankiety
    ax.add_patch(Circle(
        (-2.5, -2.8), 0.4, color="white"
    ))

    ax.add_patch(Circle(
        (2.5, -2.8), 0.4, color="white"
    ))

    # Dłonie
    ax.add_patch(Circle(
        (-2.8, -2.8), 0.35, color=kolor_skory
    ))

    ax.add_patch(Circle(
        (2.8, -2.8), 0.35, color=kolor_skory
    ))

    # =====================================
    # TWARZ
    # =====================================

    ax.add_patch(Circle(
        (0, 1.2), 1.8, color=kolor_skory
    ))

    # Uszy
    ax.add_patch(Circle(
        (-1.7, 1.2), 0.35, color=kolor_skory
    ))

    ax.add_patch(Circle(
        (1.7, 1.2), 0.35, color=kolor_skory
    ))

    # Oczy
    ax.add_patch(Circle(
        (-0.65, 1.6), 0.13, color="black"
    ))

    ax.add_patch(Circle(
        (0.65, 1.6), 0.13, color="black"
    ))

    # Nos
    ax.add_patch(Circle(
        (0, 1.1), 0.3, color="#e65c5c"
    ))

    # Broda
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
    ], color="white"))

    # Wąsy
    ax.add_patch(Ellipse(
        (-0.6, 0.5), 1.2, 0.5, color="white"
    ))

    ax.add_patch(Ellipse(
        (0.6, 0.5), 1.2, 0.5, color="white"
    ))

    # Uśmiech
    ax.plot(
        [-0.35, 0, 0.35],
        [0.05, -0.15, 0.05],
        color="black",
        linewidth=2
    )

    # =====================================
    # CZAPKA
    # =====================================

    ax.add_patch(Polygon([
        (-1.7, 2.5),
        (-1.2, 5.5),
        (0.5, 5.8),
        (1.7, 2.5)
    ], color=kolor_stroju))

    ax.add_patch(Ellipse(
        (0, 2.5), 3.8, 0.7, color="white"
    ))

    ax.add_patch(Circle(
        (0.5, 5.8), 0.45, color="white"
    ))

    # =====================================
    # PREZENTY POD CHOINKAMI
    # =====================================

    kolory_prezentow = [
        "red", "blue", "gold", "purple",
        "green", "orange", "pink"
    ]

    # Rozmieszczanie prezentów w dostępnych obszarach
    dostepne_obszary = [
        (-8.0, -5.5),
        (-5.5, -3.2),
        (3.2, 5.5),
        (5.5, 8.5)
    ]

    for i in range(liczba_prezentow):

        obszar = dostepne_obszary[
            i % len(dostepne_obszary)
        ]

        x = random.uniform(*obszar)
        y = -5.5 + (i // len(dostepne_obszary)) * 0.85

        kolor = random.choice(kolory_prezentow)

        ax.add_patch(Rectangle(
            (x, y),
            0.8,
            0.7,
            color=kolor
        ))

        # Pionowa wstążka
        ax.plot(
            [x + 0.4, x + 0.4],
            [y, y + 0.7],
            color="gold",
            linewidth=2
        )

        # Pozioma wstążka
        ax.plot(
            [x, x + 0.8],
            [y + 0.35, y + 0.35],
            color="gold",
            linewidth=2
        )

    # =====================================
    # TYTUŁ
    # =====================================

    ax.text(
        0, 7.5,
        "WESOŁYCH ŚWIĄT!",
        fontsize=25,
        color="gold",
        ha="center",
        fontweight="bold"
    )

    ax.text(
        0, 6.8,
        "Święty Mikołaj",
        fontsize=17,
        color="white",
        ha="center"
    )

    plt.tight_layout()

    return fig


# =====================================
# GENEROWANIE I WYŚWIETLANIE
# =====================================

fig = generuj_mikolaja(
    kolor_skory=kolor_skory,
    liczba_prezentow=liczba_prezentow,
    kolor_stroju=kolor_stroju,
    kolor_tla=kolor_tla,
    ilosc_sniegu=ilosc_sniegu,
    ziarno=ziarno
)

st.pyplot(fig, use_container_width=True)

plt.close(fig)

# =====================================
# INFORMACJE
# =====================================

st.success(
    f"Gotowe! Na ilustracji znajduje się "
    f"{liczba_prezentow} prezentów."
)
