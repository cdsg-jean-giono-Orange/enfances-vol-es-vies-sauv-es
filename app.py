
import streamlit as st

st.set_page_config(
    page_title="Enfances volées, vies sauvées",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# IDENTITÉ GRAPHIQUE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F1F4F8;
    color: #14243C;
}

[data-testid="stSidebar"] {
    background-color: #14243C;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

.hero {
    background: linear-gradient(135deg, #14243C, #365675);
    color: white;
    padding: 55px 25px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-family: Georgia, serif;
    font-size: clamp(30px, 5vw, 48px);
}

.hero p {
    color: #D5DBE2;
    font-size: 19px;
}

.chapter {
    background-color: white;
    border: 1px solid #D5DBE2;
    border-left: 5px solid #365675;
    padding: 22px;
    border-radius: 8px;
    min-height: 145px;
    margin-bottom: 8px;
}

.chapter h3 {
    color: #14243C;
    font-family: Georgia, serif;
}

.chapter p {
    color: #365675;
}

.stButton > button {
    background-color: #14243C;
    color: white;
    border-radius: 6px;
    width: 100%;
}

.footer {
    background-color: #14243C;
    color: #D5DBE2;
    padding: 30px;
    text-align: center;
    border-radius: 8px;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# LES CHAPITRES DU PARCOURS
# ==========================================

chapitres = {
    "Les persécutions": (
        "01",
        "Comprendre l'exclusion et les lois antisémites."
    ),
    "Les rafles d'enfants": (
        "02",
        "Arrestations, internement et déportation."
    ),
    "Les enfants cachés": (
        "03",
        "Survivre dans la clandestinité."
    ),
    "Les Justes parmi les Nations": (
        "04",
        "Des femmes et des hommes qui ont sauvé des vies."
    ),
    "Orange et le Vaucluse": (
        "05",
        "Retrouver les traces de notre histoire locale."
    ),
    "L'atlas mémoriel": (
        "06",
        "Explorer les lieux de persécution et de refuge."
    ),
    "Les destins individuels": (
        "07",
        "Retrouver des noms, des visages et des histoires."
    ),
    "Les archives historiques": (
        "08",
        "Consulter les documents et les sources."
    )
}

# ==========================================
# NAVIGATION
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Accueil"

def ouvrir_page(page):
    st.session_state.page = page

with st.sidebar:
    st.title("MÉMOIRE & HISTOIRE")
    st.caption("Orange • Vaucluse")
    st.divider()

    for page in ["Accueil"] + list(chapitres):
        st.button(
            page,
            key="menu_" + page,
            on_click=ouvrir_page,
            args=(page,)
        )

    st.divider()
    st.caption("Collège Jean Giono")
    st.caption("Parcours mémoriel • 1940-1945")

# ==========================================
# PAGE D'ACCUEIL
# ==========================================

if st.session_state.page == "Accueil":

    st.markdown("""
    <div class="hero">
        <p>COLLÈGE JEAN GIONO — ORANGE — VAUCLUSE</p>
        <h1>Enfances volées, vies sauvées</h1>
        <p>Sur les traces des enfants juifs
        et de leurs protecteurs</p>
        <h2 style="color:white;">1940 — 1945</h2>
        <hr>
        <p>Comprendre l'Histoire.
        Retrouver les destins.
        Transmettre la mémoire.</p>
    </div>
    """, unsafe_allow_html=True)

    st.header("Un parcours au cœur de la mémoire")

    st.write("""
    Ce parcours mémoriel retrace l'histoire des enfants
    juifs persécutés pendant la Seconde Guerre mondiale,
    des réseaux de sauvetage et des personnes qui leur
    sont venues en aide.

    Une attention particulière est consacrée à Orange
    et au département du Vaucluse.
    """)

    st.divider()

    recherche = st.text_input(
        "Rechercher dans le parcours",
        placeholder="Un thème, un lieu, un événement..."
    )

    elements = [
        (nom, infos)
        for nom, infos in chapitres.items()
        if recherche.lower() in (
            nom + " " + infos[1]
        ).lower()
    ]

    if not elements:
        st.info("Aucun chapitre correspondant.")

    for i in range(0, len(elements), 2):
        colonnes = st.columns(2)

        for colonne, (nom, infos) in zip(
            colonnes, elements[i:i+2]
        ):
            with colonne:
                numero, description = infos

                st.markdown(f"""
                <div class="chapter">
                    <small>CHAPITRE {numero}</small>
                    <h3>{nom}</h3>
                    <p>{description}</p>
                </div>
                """, unsafe_allow_html=True)

                st.button(
                    "Explorer le chapitre",
                    key="accueil_" + numero,
                    on_click=ouvrir_page,
                    args=(nom,)
                )

# ==========================================
# PAGES HISTORIQUES
# ==========================================

else:

    page = st.session_state.page
    numero, description = chapitres[page]

    st.button(
        "← Retour à l'accueil",
        on_click=ouvrir_page,
        args=("Accueil",)
    )

    st.markdown(f"""
    <div class="hero">
        <p>PARCOURS MÉMORIEL — CHAPITRE {numero}</p>
        <h1>{page}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)

    onglets = st.tabs([
        "Contexte historique",
        "Chronologie",
        "Biographies",
        "Documents et archives",
        "Sources"
    ])

    with onglets[0]:
        st.header("Contexte historique")
        st.info("Contenu documentaire à intégrer.")

    with onglets[1]:
        st.header("Repères chronologiques")

    with onglets[2]:
        st.header("Les parcours et les destins")

    with onglets[3]:
        st.header("Documents historiques")

    with onglets[4]:
        st.header("Sources et références")
        st.markdown("""
        - [Mémorial de la Shoah](https://www.memorialdelashoah.org/)
        - [Comité français pour Yad Vashem](https://yadvashem-france.org/)
        - [Maison d'Izieu](https://www.memorializieu.eu/)
        - [Archives nationales](https://www.archives-nationales.culture.gouv.fr/)
        """)

# ==========================================
# PIED DE PAGE
# ==========================================

st.markdown("""
<div class="footer">
    <strong>ENFANCES VOLÉES, VIES SAUVÉES</strong>
    <p>Collège Jean Giono — Orange — Vaucluse</p>
    <p>Comprendre l'Histoire. Transmettre la mémoire.</p>
</div>
""", unsafe_allow_html=True)
