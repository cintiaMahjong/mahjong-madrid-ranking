import streamlit as st
import pandas as pd
import urllib.request
import urllib.parse
import json
import os
import html
RUTA_LOGO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "logo_mahjong_madrid.png"
)
st.set_page_config(
    page_title="Liga Mahjong Madrid",
    page_icon=RUTA_LOGO if os.path.exists(RUTA_LOGO) else "🀄",
    layout="centered"
)
SUPABASE_URL = "https://gauqwlrsmxynqcokblaw.supabase.co/rest/v1" 
st.markdown(""" 
<style> 
/* ========================================================= 
   MAHJONG MADRID - DISEÑO LIMPIO Y RESPONSIVE 
   Escritorio y móvil se diseñan por separado mediante media queries. 
========================================================= */ 
* { box-sizing: border-box; } 
 
[data-testid="stSidebar"], 
[data-testid="stSidebarCollapsedControl"] { 
    display: none !important; 
} 
 
.stApp { background: #ffffff; } 
 
.block-container { 
    width: 100% !important; 
    max-width: 1100px !important; 
    margin: 0 auto !important; 
    padding: 1.25rem 1.25rem 2.5rem !important; 
} 
 
[data-testid="stAppViewContainer"] .main, 
[data-testid="stAppViewContainer"] .block-container { 
    overflow-x: hidden !important; 
} 
 
h1, h2, h3 { color: #151515 !important; } 
h1 { font-size: 2rem !important; font-weight: 800 !important; line-height: 1.1 !important; } 
h2 { font-size: 1.4rem !important; } 
h3 { font-size: 1.1rem !important; } 
 
/* Botones normales: compactos en escritorio */ 
.stButton > button { 
    width: 100% !important; 
    min-height: 40px !important; 
    height: auto !important; 
    padding: 6px 9px !important; 
    border-radius: 8px !important; 
    border: 1px solid #d6d6d6 !important; 
    background: #ffffff !important; 
    color: #151515 !important; 
    font-size: .90rem !important; 
    font-weight: 600 !important; 
    line-height: 1.1 !important; 
    box-shadow: none !important; 
} 
.stButton > button:hover { 
    border-color: #b40000 !important; 
    color: #b40000 !important; 
} 
 
/* Pestañas */ 
.stTabs [data-baseweb="tab-list"] { 
    width: 100% !important; 
    gap: 4px !important; 
} 
.stTabs [data-baseweb="tab"] { 
    flex: 1 1 0 !important; 
    min-width: 0 !important; 
    justify-content: center !important; 
    min-height: 46px !important; 
    padding: 6px 8px !important; 
    font-size: .95rem !important; 
    font-weight: 700 !important; 
} 
.stTabs [data-baseweb="tab"][aria-selected="true"] { 
    color: #14532d !important; 
} 
 
.stTabs [data-baseweb="tab-highlight"] { 
    background-color: #14532d !important; 
} 
 
/* Selector de ordenación */ 
div[role="radiogroup"] { 
    display: flex !important; 
    flex-wrap: nowrap !important; 
    gap: 6px !important; 
    width: 100% !important; 
} 
div[role="radiogroup"] label { 
    flex: 1 1 0 !important; 
    min-width: 0 !important; 
    padding: 7px 8px !important; 
    border: 1px solid #d8d8d8 !important; 
    border-radius: 8px !important; 
    background: #ffffff !important; 
    text-align: center !important; 
    font-size: .82rem !important; 
} 
 
/* Cabecera */ 
.main-header { 
    display: flex; 
    align-items: center; 
    gap: 16px; 
    margin-bottom: 8px; 
} 
.main-header-logo { width: 78px; min-width: 78px; } 
.main-header-title { min-width: 0; } 
.main-header-subtitle { 
    color: #777777; 
    font-size: .90rem; 
    line-height: 1.2; 
    margin-top: 2px; 
} 
 
/* ========================================================= 
   RANKING ESCRITORIO 
========================================================= */ 
.ranking-box { 
    width: 100%; 
    border: 1px solid #dedede; 
    border-radius: 9px; 
    overflow: hidden; 
    background: #ffffff; 
} 
.ranking-header, 
.ranking-row { 
    display: grid; 
    grid-template-columns: 52px minmax(170px, 1fr) 82px 58px 58px 82px 68px 68px 82px; 
    column-gap: 5px; 
    align-items: center; 
    width: 100%; 
    padding-left: 9px; 
    padding-right: 9px; 
} 
.ranking-header { 
    min-height: 48px; 
    background: #14532d; 
    color: #ffffff; 
    font-size: .76rem; 
    font-weight: 800; 
} 
.ranking-row { 
    min-height: 50px; 
    border-top: 1px solid #e5e5e5; 
    background: #ffffff; 
    font-size: .86rem; 
} 
.ranking-row:nth-child(odd) { background: #fff9df; } 
.ranking-cell { min-width: 0; } 
.ranking-position { text-align: center; font-weight: 800; } 
.ranking-value { text-align: center; font-weight: 700; white-space: nowrap; } 
.ranking-player-link { 
    display: block; 
    width: 100%; 
    color: #111111; 
    text-decoration: underline; 
    text-decoration-thickness: 1px; 
    text-underline-offset: 3px; 
    white-space: nowrap; 
    overflow: hidden; 
    text-overflow: ellipsis; 
    cursor: pointer; 
    font-weight: 600; 
} 
.ranking-player-link:hover { color: #b40000; } 
 
/* ========================================================= 
   FICHA / HISTORIAL 
========================================================= */ 
.player-title { 
    font-size: 1.45rem; 
    font-weight: 800; 
    color: #111111; 
    margin: 8px 0 12px; 
    overflow-wrap: anywhere; 
} 
.match-header { 
    background: #f2f7f3; 
    color: #17612e; 
    border-left: 4px solid #17612e; 
    padding: 9px 12px; 
    border-radius: 7px; 
    margin: 13px 0 5px; 
    font-weight: 700; 
} 
.match-col-header { 
    font-size: .76rem; 
    color: #666666; 
    font-weight: 700; 
    padding: 4px 5px; 
} 
.match-cell { 
    background: #ffffff; 
    border-bottom: 1px solid #eeeeee; 
    padding: 7px 5px; 
    font-size: .88rem; 
} 
.match-cell-selected { 
    background: #fff8d9; 
    border-bottom: 1px solid #eadf9c; 
    padding: 7px 5px; 
    font-weight: 700; 
    font-size: .88rem; 
} 
 
[data-testid="stMetric"] { 
    border: 1px solid #e1e1e1 !important; 
    border-radius: 9px !important; 
    padding: 9px !important; 
    background: #fafafa !important; 
    min-width: 0 !important; 
} 
[data-testid="stMetricLabel"] { font-size: .72rem !important; } 
[data-testid="stMetricValue"] { font-size: 1.25rem !important; } 
 
/* ========================================================= 
   RANKING MÓVIL: HTML PURO, SIN st.button NI st.columns 
   Esto es deliberado: evita que Streamlit apile o agrande botones. 
========================================================= */ 
.mobile-ranking { 
    width: 100%; 
    max-width: 100%; 
    border: 1px solid #dedede; 
    border-radius: 8px; 
    overflow: hidden; 
} 
.mobile-ranking-header, 
.mobile-ranking-row { 
    display: grid; 
    grid-template-columns: 38px minmax(0, 1fr) 74px; 
    width: 100%; 
    align-items: center; 
} 
.mobile-ranking-header { 
    min-height: 43px; 
    padding: 0 7px; 
    background: #14532d; 
    color: #ffffff; 
    font-size: .70rem; 
    font-weight: 800; 
} 
.mobile-ranking-row { 
    min-height: 44px; 
    padding: 0 7px; 
    border-top: 1px solid #e5e5e5; 
    background: #ffffff; 
    text-decoration: none !important; 
} 
.mobile-ranking-row:nth-child(odd) { background: #fff9df; } 
.mobile-pos { text-align: center; font-size: .90rem; font-weight: 800; } 
.mobile-name { 
    min-width: 0; 
    padding: 0 5px; 
    color: #111111; 
    font-size: .82rem; 
    font-weight: 600; 
    line-height: 1; 
    white-space: nowrap; 
    overflow: hidden; 
    text-overflow: ellipsis; 
} 
.mobile-value { 
    text-align: right; 
    padding-right: 1px; 
    color: #111111; 
    font-size: .80rem; 
    font-weight: 800; 
    white-space: nowrap; 
} 
.mobile-ranking-row:hover .mobile-name { color: #b40000; } 
 
@media (max-width: 700px) { 
    .block-container { 
        width: 100% !important; 
        max-width: 100% !important; 
        padding: .55rem .45rem 1.4rem !important; 
    } 
 
    h1 { font-size: 1.35rem !important; } 
    h2 { font-size: 1.15rem !important; } 
    h3 { font-size: 1rem !important; } 
 
    .main-header { gap: 9px; margin-bottom: 5px; } 
    .main-header-logo { width: 54px; min-width: 54px; } 
    .main-header-subtitle { font-size: .72rem; } 
 
    .stTabs [data-baseweb="tab"] { 
        min-height: 40px !important; 
        padding: 4px 3px !important; 
        font-size: .78rem !important; 
    } 
 
    div[role="radiogroup"] { 
        gap: 3px !important; 
    } 
    div[role="radiogroup"] label { 
        padding: 6px 3px !important; 
        font-size: .68rem !important; 
        line-height: 1 !important; 
    } 
 
    /* Los botones normales de otras pantallas sí se mantienen usables, 
       pero NO intervienen en el ranking móvil. */ 
    .stButton > button { 
        min-height: 38px !important; 
        padding: 5px 7px !important; 
        font-size: .82rem !important; 
    } 
 
    .mobile-ranking-header, 
    .mobile-ranking-row { 
        grid-template-columns: 36px minmax(0, 1fr) 72px; 
    } 
    .mobile-ranking-header { 
        min-height: 40px; 
        font-size: .66rem; 
    } 
    .mobile-ranking-row { 
        min-height: 43px; 
    } 
    .mobile-pos { font-size: .86rem; } 
    .mobile-name { font-size: .78rem; padding: 0 4px; } 
    .mobile-value { font-size: .76rem; } 
 
    [data-testid="stMetric"] { padding: 6px 5px !important; } 
    [data-testid="stMetricLabel"] { font-size: .62rem !important; } 
    [data-testid="stMetricValue"] { font-size: .98rem !important; } 
 
    .match-cell, .match-cell-selected { 
        font-size: .80rem; 
        padding: 6px 4px; 
    } 
} 
 
@media (max-width: 380px) { 
    .block-container { padding-left: .28rem !important; padding-right: .28rem !important; } 
    .main-header-logo { width: 48px; min-width: 48px; } 
    h1 { font-size: 1.22rem !important; } 
    .mobile-ranking-header, 
    .mobile-ranking-row { grid-template-columns: 34px minmax(0, 1fr) 68px; } 
    .mobile-name { font-size: .75rem; } 
    .mobile-value { font-size: .73rem; } 
} 

/* Ranking especial de torneos MCR */
.torneo-ranking { width:100%; border:1px solid #dedede; border-radius:9px; overflow:hidden; }
.torneo-header, .torneo-row { display:grid; grid-template-columns:58px minmax(0,1fr) 100px 120px; gap:6px; align-items:center; padding:10px 12px; }
.torneo-header { background:#14532d; color:#fff; font-size:.82rem; font-weight:800; }
.torneo-row { min-height:48px; border-top:1px solid #e5e5e5; background:#fff; font-size:.9rem; }
.torneo-row:nth-child(odd) { background:#fff9df; }
.torneo-num { text-align:center; font-weight:800; }
.torneo-val { text-align:center; font-weight:800; white-space:nowrap; }
.torneo-player { color:#111; font-weight:650; text-decoration:underline; text-underline-offset:3px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.torneo-mobile-header, .torneo-mobile-row { display:grid; grid-template-columns:36px minmax(0,1fr) 58px 76px; gap:3px; align-items:center; padding:9px 6px; }
.torneo-mobile-header { background:#14532d; color:#fff; font-size:.68rem; font-weight:800; }
.torneo-mobile-row { min-height:43px; border-top:1px solid #e5e5e5; color:#111; text-decoration:none !important; font-size:.78rem; }
.torneo-mobile-row:nth-child(odd) { background:#fff9df; }
.torneo-mobile-name { min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; font-weight:650; }
@media (max-width:700px) {
 .torneo-header, .torneo-row { grid-template-columns:36px minmax(0,1fr) 58px 76px; gap:3px; padding:9px 6px; }
 .torneo-header { font-size:.68rem; }
 .torneo-row { font-size:.78rem; }
}

/* =========================================
    DEL JUGADOR
========================================= */

.player-stats-card,
.rivals-section {
    border: 1px solid #dedede;
    border-radius: 9px;
    background: #ffffff;
    padding: 18px 20px;
    margin: 10px 0 16px;
}

.player-stats-title {
    color: #17612e;
    font-size: 1.18rem;
    font-weight: 800;
}

.player-stats-subtitle {
    color: #777;
    font-size: .82rem;
    margin-bottom: 18px;
}

.stats-position-row {
    display: grid;
    grid-template-columns: 28px minmax(0, 1fr) 72px;
    gap: 9px;
    align-items: center;
    margin: 13px 0;
}

.stats-position-label {
    color: #111;
    font-size: .88rem;
    font-weight: 600;
}

.stats-bar-track {
    height: 16px;
    background: #f0eee8;
    border-radius: 3px;
    overflow: hidden;
}

.stats-bar-fill {
    height: 100%;
    border-radius: 3px;
}

.stats-bar-1 { background: #c49a35; }
.stats-bar-2 { background: #929da3; }
.stats-bar-3 { background: #b4774c; }
.stats-bar-4 { background: #a84f57; }
.stats-bar-5 { background: #668b70; }

.stats-position-percent {
    color: #111;
    font-size: .86rem;
    text-align: right;
    white-space: nowrap;
}

/* =========================================
   RIVALES HABITUALES
========================================= */

.rivals-title {
    color: #17612e;
    font-size: 1.08rem;
    font-weight: 800;
    margin-bottom: 12px;
}

.rivals-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
}

.rival-card {
    min-width: 0;
    border: 1px solid #e6e6e6;
    border-radius: 8px;
    padding: 11px 12px;
    background: #fcfcfb;
}

.rival-card-title {
    color: #222;
    font-size: .91rem;
    font-weight: 800;
}

.rival-card-subtitle {
    color: #777;
    font-size: .73rem;
    margin: 2px 0 9px;
}

.rival-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    padding: 7px 0;
    border-top: 1px solid #ededed;
    font-size: .84rem;
}

.rival-name {
    min-width: 0;
    overflow-wrap: anywhere;
    color: #222;
}

.rival-count {
    color: #17612e;
    white-space: nowrap;
}

.rival-empty {
    color: #777;
    font-size: .82rem;
    padding: 8px 0;
}
.rival-name {
    color: inherit;
    text-decoration: none;
    cursor: pointer;
}

.rival-name:hover {
    color: #b08d45;
    text-decoration: underline;
}
@media (max-width: 700px) {
    .player-stats-card,
    .rivals-section {
        padding: 14px 12px;
    }

    .rivals-grid {
        grid-template-columns: 1fr;
    }

    .stats-position-row {
        grid-template-columns: 27px minmax(0, 1fr) 66px;
        gap: 7px;
    }
}

</style> 
""", unsafe_allow_html=True) 
def supabase_get(tabla, parametros=None): 
    key = st.secrets["SUPABASE_KEY"] 
    url = f"{SUPABASE_URL}/{tabla}" 
    if parametros: 
        query = urllib.parse.urlencode(parametros) 
        url += f"?{query}" 
    request = urllib.request.Request( 
        url, 
        headers={ 
            "apikey": key, 
            "Authorization": f"Bearer {key}", 
            "Content-Type": "application/json" 
        } 
    ) 
    with urllib.request.urlopen(request) as response: 
        contenido = response.read().decode("utf-8") 
    return json.loads(contenido) 
@st.cache_data(ttl=60) 
def cargar_datos(): 
    jugadores = supabase_get("jugadores", {"select": "*"}) 
    partidas = supabase_get("partidas", {"select": "*"}) 
    resultados = supabase_get("resultados_partidas", {"select": "*"}) 
    return ( 
        pd.DataFrame(jugadores), 
        pd.DataFrame(partidas), 
        pd.DataFrame(resultados) 
    ) 
try: 
    df_jugadores, df_partidas, df_resultados = cargar_datos() 
except Exception as e: 
    st.error("No se han podido cargar los datos de Supabase.") 
    st.exception(e) 
    st.stop() 
datos = df_resultados.copy() 
if not df_partidas.empty: 
    columnas_partidas = [ 
        c for c in [ 
            "id", "fecha", "tipo_juego", "temporada", 
            "nombre", "nombre_partida" 
        ] if c in df_partidas.columns 
    ] 
    if "id" in columnas_partidas: 
        partidas_merge = df_partidas[columnas_partidas].copy() 
        partidas_merge = partidas_merge.rename(columns={"id": "partida_id"}) 
        datos = datos.merge(partidas_merge, on="partida_id", how="left") 
if not df_jugadores.empty: 
    columnas_jugadores = [ 
        c for c in ["id", "nombre", "name"] 
        if c in df_jugadores.columns 
    ] 
    if "id" in columnas_jugadores: 
        jugadores_merge = df_jugadores[columnas_jugadores].copy() 
        if "nombre" not in jugadores_merge.columns and "name" in jugadores_merge.columns: 
            jugadores_merge["nombre"] = jugadores_merge["name"] 
        if "nombre" in jugadores_merge.columns: 
            jugadores_merge = jugadores_merge[["id", "nombre"]] 
            jugadores_merge = jugadores_merge.rename(columns={ 
                "id": "jugador_id", 
                "nombre": "nombre_jugador" 
            }) 
            datos = datos.merge(jugadores_merge, on="jugador_id", how="left") 
if "puntuacion" in datos.columns: 
    datos["puntuacion"] = pd.to_numeric( 
        datos["puntuacion"], errors="coerce" 
    ).fillna(0) 
else: 
    datos["puntuacion"] = 0 
if "posicion" in datos.columns: 
    datos["posicion"] = pd.to_numeric( 
        datos["posicion"], errors="coerce" 
    ) 
else: 
    datos["posicion"] = pd.NA 
if "tipo_juego" not in datos.columns: 
    datos["tipo_juego"] = "" 
if "temporada" not in datos.columns: 
    datos["temporada"] = "" 
datos["tipo_juego"] = datos["tipo_juego"].fillna("").astype(str).str.strip().str.upper() 
datos["temporada"] = datos["temporada"].fillna("").astype(str).str.strip() 
if "nombre_jugador" not in datos.columns: 
    datos["nombre_jugador"] = "Jugador" 
else: 
    datos["nombre_jugador"] = datos["nombre_jugador"].fillna("Jugador").astype(str) 
if "jugador_id" not in datos.columns: 
    datos["jugador_id"] = "" 
if "jugador_seleccionado" not in st.session_state: 
    st.session_state.jugador_seleccionado = None 
# En móvil el nombre es un enlace HTML, no un botón de Streamlit. 
# Así la fila nunca se apila ni crece de tamaño. 
if "jugador_id" in st.query_params: 
    st.session_state.jugador_seleccionado = str(st.query_params["jugador_id"]) 
def ordenar_temporada(valor): 
    try: 
        for parte in str(valor).split(): 
            if parte.isdigit(): 
                return int(parte) 
        return 9999 
    except Exception: 
        return 9999 
def obtener_temporadas(): 
    if "temporada" not in df_partidas.columns: 
        return [] 
    temporadas = ( 
        df_partidas["temporada"] 
        .dropna() 
        .astype(str) 
        .str.strip() 
        .drop_duplicates() 
        .tolist() 
    ) 
    return sorted(temporadas, key=ordenar_temporada, reverse=True) 
def crear_ranking(tipo_juego, temporada): 
    df = datos.copy() 
    df = df[ 
        (df["tipo_juego"] == tipo_juego) & 
        (df["temporada"] == temporada) 
    ].copy() 
    if df.empty: 
        return pd.DataFrame() 
    df = df.drop_duplicates(subset=["partida_id", "jugador_id"]).copy() 
    df["puntuacion"] = pd.to_numeric( 
        df["puntuacion"], errors="coerce" 
    ).fillna(0) 
    df["posicion"] = pd.to_numeric( 
        df["posicion"], errors="coerce" 
    ) 
    # Minipuntos: suma de la puntuación original de las partidas.
    # En MCR, Puntos se calcula por posición; en Riichi se mantiene
    # el cálculo original (suma de puntuacion).
    df["Minipuntos"] = df["puntuacion"]
    if tipo_juego == "MCR":
        # Detectar automáticamente si cada partida se jugó con 4 o 5 jugadores.
        df["JugadoresPartida"] = df.groupby("partida_id")["jugador_id"].transform("nunique")

        puntos_4_jugadores = {1: 4, 2: 2, 3: 1, 4: 0}
        puntos_5_jugadores = {1: 4, 2: 2, 3: 1, 4: 0.5, 5: 0}

        df["PuntosPosicion"] = df["posicion"].map(puntos_4_jugadores)
        mascara_5_jugadores = df["JugadoresPartida"] >= 5
        df.loc[mascara_5_jugadores, "PuntosPosicion"] = (
            df.loc[mascara_5_jugadores, "posicion"].map(puntos_5_jugadores)
        )
        df["PuntosPosicion"] = df["PuntosPosicion"].fillna(0)
        columna_puntos = "PuntosPosicion"
    else:
        df["PuntosPosicion"] = df["puntuacion"]
        columna_puntos = "PuntosPosicion"

    ranking = (
        df.groupby(["jugador_id", "nombre_jugador"], as_index=False)
        .agg(
            Puntos=("PuntosPosicion", "sum"),
            Minipuntos=("Minipuntos", "sum"),
            Partidas=("partida_id", "nunique"),
            Media=("puntuacion", "mean"),
            PuntuacionMaxima=("puntuacion", "max")
        )
    ) 
    ganadas = ( 
        df[df["posicion"] == 1] 
        .groupby("jugador_id")["partida_id"] 
        .nunique() 
        .reset_index(name="Ganadas") 
    ) 
    ranking = ranking.merge(ganadas, on="jugador_id", how="left") 
    ranking["Ganadas"] = ranking["Ganadas"].fillna(0).astype(int) 
    ranking["Winrate"] = ( 
        ranking["Ganadas"] / ranking["Partidas"] * 100 
    ).fillna(0).round(1) 
    posiciones = ( 
        df.groupby("jugador_id") 
        .agg(SumaPosiciones=("posicion", "sum")) 
        .reset_index() 
    ) 
    ranking = ranking.merge(posiciones, on="jugador_id", how="left") 
    ranking["MediaPosicion"] = ( 
        ranking["SumaPosiciones"] / ranking["Partidas"] 
    ).round(2) 
    # Conservar los medios puntos de las mesas MCR de 5 jugadores.
    ranking["Puntos"] = ranking["Puntos"].round(1)
    ranking["Minipuntos"] = ranking["Minipuntos"].round().astype(int)
    ranking["Media"] = ranking["Media"].round(1) 
    ranking["PuntuacionMaxima"] = ranking["PuntuacionMaxima"].round().astype(int) 
    ranking["MediaPosicion"] = ranking["MediaPosicion"].fillna(0).round(2) 
    if tipo_juego == "MCR":
        ranking = ranking.sort_values(
            ["Puntos", "Minipuntos"], ascending=[False, False], kind="mergesort"
        ).reset_index(drop=True)
    else:
        ranking = ranking.sort_values(
            "Puntos", ascending=False, kind="mergesort"
        ).reset_index(drop=True) 
    ranking["Posición"] = ranking.index + 1 
    return ranking[[ 
        "Posición", "jugador_id", "nombre_jugador", "Puntos", "Minipuntos",
        "Partidas", "Ganadas", "Winrate", "Media", 
        "PuntuacionMaxima", "MediaPosicion" 
    ]] 
def es_dispositivo_movil(): 
    try: 
        user_agent = st.context.headers.get("User-Agent", "").lower() 
    except Exception: 
        user_agent = "" 
    return any(x in user_agent for x in [ 
        "android", "iphone", "ipad", "ipod", "mobile" 
    ]) 
def mostrar_indicadores(jugador_id, tipo_juego, temporada): 
    ranking = crear_ranking(tipo_juego, temporada) 
    if ranking.empty: 
        st.info("No hay datos para esta temporada.") 
        return 
    fila_jugador = ranking[ 
        ranking["jugador_id"].astype(str) == str(jugador_id) 
    ] 
    if fila_jugador.empty: 
        st.info(f"Este jugador no tiene partidas de {tipo_juego} en esta temporada.") 
        return 
    fila = fila_jugador.iloc[0] 
    c1, c2, c3 = st.columns(3) 
    with c1: 
        st.metric("Puntos", int(fila["Puntos"])) 
    with c2: 
        st.metric("Partidas", int(fila["Partidas"])) 
    with c3: 
        st.metric("Posición", int(fila["Posición"])) 
    c4, c5, c6 = st.columns(3) 
    with c4: 
        st.metric("WINRATE", f"{float(fila['Winrate']):.1f}%") 
    with c5: 
        st.metric("Ganadas", int(fila["Ganadas"])) 
    with c6: 
        st.metric("Media posición", f"{float(fila['MediaPosicion']):.2f}") 
    c7, c8 = st.columns(2) 
    with c7: 
        st.metric("Puntuación media", f"{float(fila['Media']):.1f}") 
    with c8: 
        st.metric("Puntuación máxima", int(fila["PuntuacionMaxima"])) 
def mostrar_distribucion_posiciones(jugador_id, tipo_juego, temporada): 
    df = datos[ 
        (datos["jugador_id"].astype(str) == str(jugador_id)) & 
        (datos["tipo_juego"] == tipo_juego) & 
        (datos["temporada"] == temporada) 
    ].copy() 
    if df.empty: 
        return 
    df = df.drop_duplicates(subset=["partida_id", "jugador_id"]) 
    df["posicion"] = pd.to_numeric(df["posicion"], errors="coerce") 
    valores = [int((df["posicion"] == i).sum()) for i in range(1, 6)] 
    st.subheader("📊 Posiciones") 
    tabla = pd.DataFrame({ 
        "🥇 1ª": [valores[0]], 
        "🥈 2ª": [valores[1]], 
        "🥉 3ª": [valores[2]], 
        "4ª": [valores[3]], 
        "5ª": [valores[4]] 
    }) 
    st.table(tabla) 
def mostrar_historial(jugador_id, tipo_juego, temporada): 
    jugador_id_texto = str(jugador_id) 
    datos_jugador = datos[ 
        (datos["jugador_id"].astype(str) == jugador_id_texto) & 
        (datos["tipo_juego"] == tipo_juego) & 
        (datos["temporada"] == temporada) 
    ].copy() 
    if datos_jugador.empty: 
        st.info(f"Este jugador no tiene partidas de {tipo_juego} en esta temporada.") 
        return 
    ids_partidas = datos_jugador["partida_id"].dropna().unique() 
    partidas_jugador = datos[ 
        datos["partida_id"].isin(ids_partidas) 
    ].copy() 
    partidas_jugador = partidas_jugador[ 
        (partidas_jugador["tipo_juego"] == tipo_juego) & 
        (partidas_jugador["temporada"] == temporada) 
    ].copy() 
    if partidas_jugador.empty: 
        st.info("No hay historial.") 
        return 
    partidas_info = ( 
        partidas_jugador[["partida_id", "fecha"]] 
        .drop_duplicates() 
        .copy() 
    ) 
    partidas_info["fecha_orden"] = pd.to_datetime( 
        partidas_info["fecha"], errors="coerce" 
    ) 
    partidas_info = partidas_info.sort_values( 
        "fecha_orden", ascending=False 
    ) 
    for _, partida in partidas_info.iterrows(): 
        partida_id = partida["partida_id"] 
        datos_partida = partidas_jugador[ 
            partidas_jugador["partida_id"] == partida_id 
        ].copy() 
        if datos_partida.empty: 
            continue 
        datos_partida = datos_partida.sort_values( 
            "posicion", ascending=True, na_position="last" 
        ) 
        try: 
            fecha_formateada = pd.to_datetime(partida["fecha"]).strftime("%d/%m/%Y") 
        except Exception: 
            fecha_formateada = str(partida["fecha"]) 
        nombre_partida = "" 
        if "nombre_partida" in datos_partida.columns: 
            valores = datos_partida["nombre_partida"].dropna() 
            if not valores.empty: 
                nombre_partida = str(valores.iloc[0]).strip() 
        if not nombre_partida and "nombre" in datos_partida.columns: 
            valores = datos_partida["nombre"].dropna() 
            if not valores.empty: 
                nombre_partida = str(valores.iloc[0]).strip() 
        titulo = ( 
            f"{fecha_formateada} · {nombre_partida}" 
            if nombre_partida else fecha_formateada 
        ) 
        st.markdown( 
            f'<div class="match-header">{titulo}</div>', 
            unsafe_allow_html=True 
        ) 
        h1, h2, h3 = st.columns([3, 1, 1]) 
        with h1: 
            st.markdown('<div class="match-col-header">JUGADOR</div>', unsafe_allow_html=True) 
        with h2: 
            st.markdown('<div class="match-col-header">PUNTOS</div>', unsafe_allow_html=True) 
        with h3: 
            st.markdown('<div class="match-col-header">POS.</div>', unsafe_allow_html=True) 
        for _, fila in datos_partida.iterrows(): 
            nombre = str(fila.get("nombre_jugador", "Jugador")) 
            try: 
                puntuacion = int(round(float(fila.get("puntuacion", 0)))) 
            except Exception: 
                puntuacion = 0 
            try: 
                posicion = int(float(fila.get("posicion", ""))) 
            except Exception: 
                posicion = "" 
            seleccionado = str(fila["jugador_id"]) == jugador_id_texto 
            clase = "match-cell-selected" if seleccionado else "match-cell" 
            c1, c2, c3 = st.columns([3, 1, 1]) 
            with c1: 
                st.markdown(f'<div class="{clase}">{nombre}</div>', unsafe_allow_html=True) 
            with c2: 
                st.markdown(f'<div class="{clase}" style="text-align:center">{puntuacion}</div>', unsafe_allow_html=True) 
            with c3: 
                st.markdown(f'<div class="{clase}" style="text-align:center">{posicion}</div>', unsafe_allow_html=True) 
def mostrar_ficha(jugador_id): 
    cab1, cab2 = st.columns([3, 1]) 
    with cab1: 
        st.title("🀄 Ficha del jugador") 
    with cab2: 
        if st.button("← Volver", key="volver_arriba", use_container_width=True): 
            st.session_state.jugador_seleccionado = None 
            st.query_params.clear() 
            st.rerun() 
    jugador_id_texto = str(jugador_id) 
    nombre_jugador = "Jugador" 
    if not df_jugadores.empty and "id" in df_jugadores.columns: 
        encontrados = df_jugadores[ 
            df_jugadores["id"].astype(str) == jugador_id_texto 
        ] 
        if not encontrados.empty: 
            if "nombre" in encontrados.columns: 
                nombre_jugador = str(encontrados.iloc[0]["nombre"]) 
            elif "name" in encontrados.columns: 
                nombre_jugador = str(encontrados.iloc[0]["name"]) 
    if nombre_jugador == "Jugador": 
        encontrados = datos[ 
            datos["jugador_id"].astype(str) == jugador_id_texto 
        ] 
        if encontrados.empty: 
            st.error("No se ha encontrado el jugador.") 
            return 
        nombre_jugador = str(encontrados.iloc[0]["nombre_jugador"]) 
    st.markdown( 
        f'<div class="player-title">{nombre_jugador}</div>', 
        unsafe_allow_html=True 
    ) 
    temporadas_ficha = obtener_temporadas() 
    if not temporadas_ficha: 
        st.warning("No se han encontrado temporadas en la tabla de partidas.") 
        return 
    tab_mcr, tab_riichi = st.tabs(["🀄 MCR", "🀄 RIICHI"]) 
    with tab_mcr: 
        tabs = st.tabs(temporadas_ficha) 
        for temporada, tab in zip(temporadas_ficha, tabs): 
            with tab: 
                st.subheader(temporada) 
                mostrar_indicadores(jugador_id, "MCR", temporada) 
                st.divider() 
                mostrar_distribucion_posiciones(jugador_id, "MCR", temporada) 
                st.divider() 
                mostrar_rivales( jugador_id, "MCR", temporada)
                st.subheader("📋 Historial") 
                mostrar_historial(jugador_id, "MCR", temporada) 
    with tab_riichi: 
        tabs = st.tabs(temporadas_ficha) 
        for temporada, tab in zip(temporadas_ficha, tabs): 
            with tab: 
                st.subheader(temporada) 
                mostrar_indicadores(jugador_id, "RIICHI", temporada) 
                st.divider() 
                mostrar_rivales( jugador_id, "RIICHI", temporada)
                mostrar_distribucion_posiciones(jugador_id, "RIICHI", temporada) 
                st.divider() 
                st.subheader("📋 Historial") 
                mostrar_historial(jugador_id, "RIICHI", temporada) 
    st.divider() 
    if st.button("← Volver al ranking", key="volver_abajo", use_container_width=True): 
        st.session_state.jugador_seleccionado = None 
        st.query_params.clear() 
        st.rerun() 
def limpiar_criterio(criterio):
    return (
        criterio.replace("📈 ", "")
        .replace("🏆 ", "")
        .replace("🎯 ", "")
    )


def formatear_puntos(valor):
    """Muestra puntos enteros sin decimales y medios puntos con un decimal."""
    return f"{float(valor):.1f}".rstrip("0").rstrip(".")

def mostrar_distribucion_posiciones(jugador_id, tipo_juego, temporada):

    df = datos[
        (datos["jugador_id"].astype(str) == str(jugador_id)) &
        (datos["tipo_juego"] == tipo_juego) &
        (datos["temporada"] == temporada)
    ].copy()

    if df.empty:
        return

    # Evitar duplicados: una sola posición por jugador y partida.
    df = df.drop_duplicates(
        subset=["partida_id", "jugador_id"]
    )

    # Convertir posiciones a números y mantener únicamente del 1 al 5.
    df["posicion"] = pd.to_numeric(
        df["posicion"], errors="coerce"
    )
    df = df[df["posicion"].between(1, 5)]

    if df.empty:
        return

    total = len(df)
    conteo = df["posicion"].value_counts().to_dict()
    max_cantidad = max([int(conteo.get(i, 0)) for i in range(1, 6)] or [1])

    # Primer gráfico: número absoluto de veces en cada posición.
    barras_conteo = []

    for posicion in range(1, 6):
        cantidad = int(conteo.get(posicion, 0))
        ancho = cantidad / max_cantidad * 100 if max_cantidad else 0

        barra = (
            '<div class="stats-position-row">'
                '<div class="stats-position-label">'
                    f'{posicion}.º'
                '</div>'
                '<div class="stats-bar-track">'
                    f'<div class="stats-bar-fill stats-bar-{posicion}" '
                    f'style="width:{ancho:.2f}%;">'
                    '</div>'
                '</div>'
                '<div class="stats-position-percent">'
                    f'{cantidad} veces'
                '</div>'
            '</div>'
        )
        barras_conteo.append(barra)

    contenido_conteo = (
        '<div class="player-stats-card">'
            '<div class="player-stats-title">'
                'Veces en cada posición'
            '</div>'
            '<div class="player-stats-subtitle">'
                f'{total} partidas de {html.escape(str(tipo_juego))}'
            '</div>'
            + ''.join(barras_conteo) +
        '</div>'
    )

    st.markdown(contenido_conteo, unsafe_allow_html=True)

    # Segundo gráfico: distribución porcentual (se conserva el gráfico actual).
    barras_porcentaje = []

    for posicion in range(1, 6):
        cantidad = int(conteo.get(posicion, 0))
        porcentaje = cantidad / total * 100
        porcentaje_txt = f"{porcentaje:.2f}".replace(".", ",")

        barra = (
            '<div class="stats-position-row">'
                '<div class="stats-position-label">'
                    f'{posicion}.º'
                '</div>'
                '<div class="stats-bar-track">'
                    f'<div class="stats-bar-fill stats-bar-{posicion}" '
                    f'style="width:{porcentaje:.2f}%;">'
                    '</div>'
                '</div>'
                '<div class="stats-position-percent">'
                    f'{porcentaje_txt} %'
                '</div>'
            '</div>'
        )
        barras_porcentaje.append(barra)

    contenido_porcentaje = (
        '<div class="player-stats-card">'
            '<div class="player-stats-title">'
                'Estadísticas · Porcentaje'
            '</div>'
            '<div class="player-stats-subtitle">'
                f'{total} partidas de {html.escape(str(tipo_juego))}'
            '</div>'
            + ''.join(barras_porcentaje) +
        '</div>'
    )

    st.markdown(contenido_porcentaje, unsafe_allow_html=True)

def mostrar_rivales(jugador_id, tipo_juego, temporada):

    jugador_id = str(jugador_id)

    df_jugador = datos[
        (datos["jugador_id"].astype(str) == jugador_id) &
        (datos["tipo_juego"] == tipo_juego) &
        (datos["temporada"] == temporada)
    ].copy()

    if df_jugador.empty:
        return

    df_jugador = df_jugador.drop_duplicates(
        subset=["partida_id", "jugador_id"]
    )

    # Total de partidas del jugador
    total_partidas = df_jugador["partida_id"].nunique()

    if total_partidas == 0:
        return

    # Obtener partidas compartidas
    ids_partidas = df_jugador["partida_id"].dropna().unique()

    enfrentamientos = datos[
        (datos["partida_id"].isin(ids_partidas)) &
        (datos["tipo_juego"] == tipo_juego) &
        (datos["temporada"] == temporada)
    ].copy()

    enfrentamientos = enfrentamientos.drop_duplicates(
        subset=["partida_id", "jugador_id"]
    )

    enfrentamientos["posicion"] = pd.to_numeric(
        enfrentamientos["posicion"],
        errors="coerce"
    )

    # Posición del jugador seleccionado
    posiciones_jugador = df_jugador[
        ["partida_id", "posicion"]
    ].copy()

    posiciones_jugador["posicion"] = pd.to_numeric(
        posiciones_jugador["posicion"],
        errors="coerce"
    )

    posiciones_jugador = posiciones_jugador.rename(
        columns={"posicion": "posicion_jugador"}
    )

    # Obtener rivales de las mismas partidas
    rivales = enfrentamientos[
        enfrentamientos["jugador_id"].astype(str) != jugador_id
    ].merge(
        posiciones_jugador,
        on="partida_id",
        how="inner"
    )

    if rivales.empty:
        return

    rivales["nombre_jugador"] = (
        rivales["nombre_jugador"]
        .fillna("Jugador")
        .astype(str)
    )

    # --------------------------------------------------
    # 1. TOP 5: jugadores con los que más partidas comparte
    # --------------------------------------------------

    mas_frecuentes = (
        rivales.groupby(
            ["jugador_id", "nombre_jugador"]
        )["partida_id"]
        .nunique()
        .sort_values(ascending=False)
        .head(5)
    )

    # --------------------------------------------------
    # 2. TOP 5: jugadores que terminan por delante
    # --------------------------------------------------

    derrotas = rivales[
        rivales["posicion"].notna() &
        rivales["posicion_jugador"].notna() &
        (rivales["posicion"] < rivales["posicion_jugador"])
    ]

    mas_derrotas = (
        derrotas.groupby(
            ["jugador_id", "nombre_jugador"]
        )["partida_id"]
        .nunique()
        .sort_values(ascending=False)
        .head(5)
    )

    # --------------------------------------------------
    # 3. TOP 5: jugadores a los que gana más veces
    # --------------------------------------------------

    victorias = rivales[
        rivales["posicion"].notna() &
        rivales["posicion_jugador"].notna() &
        (rivales["posicion_jugador"] < rivales["posicion"])
    ]

    mas_victorias = (
        victorias.groupby(
            ["jugador_id", "nombre_jugador"]
        )["partida_id"]
        .nunique()
        .sort_values(ascending=False)
        .head(5)
    )

    # --------------------------------------------------
    # CREAR FILAS HTML
    # --------------------------------------------------

    def crear_filas(serie):

        if serie.empty:
            return (
                '<div class="rival-empty">'
                'Todavía no hay datos suficientes.'
                '</div>'
            )

        resultado = ""

        for (id_rival, nombre), cantidad in serie.items():

            resultado += (
                '<div class="rival-row">'

                    '<a class="rival-name" '
                    f'href="?jugador_id={html.escape(str(id_rival))}" '
                    'target="_self">'
                        f'{html.escape(str(nombre))}'
                    '</a>'

                    '<strong class="rival-count">'
                        f'{int(cantidad)} / {total_partidas}'
                    '</strong>'

                '</div>'
            )

        return resultado

    # --------------------------------------------------
    # CONSTRUIR HTML COMPLETO
    # --------------------------------------------------

    contenido = (
        '<div class="rivals-section">'

            '<div class="rivals-title">'
                '🤝 Rivales habituales'
            '</div>'

            '<div class="rivals-grid">'

                '<div class="rival-card">'

                    '<div class="rival-card-title">'
                        'Con quién juega más'
                    '</div>'

                    '<div class="rival-card-subtitle">'
                        'Partidas  / Total jugadas'
                    '</div>'

                    + crear_filas(mas_frecuentes) +

                '</div>'

                '<div class="rival-card">'

                    '<div class="rival-card-title">'
                        'Quién le gana más veces'
                    '</div>'

                    '<div class="rival-card-subtitle">'
                        'Partidas / Total jugadas'
                    '</div>'

                    + crear_filas(mas_derrotas) +

                '</div>'

                '<div class="rival-card">'

                    '<div class="rival-card-title">'
                        'A quién gana más'
                    '</div>'

                    '<div class="rival-card-subtitle">'
                        'Partidas  / Total jugadas'
                    '</div>'

                    + crear_filas(mas_victorias) +

                '</div>'

            '</div>'

        '</div>'
    )

    st.markdown(contenido, unsafe_allow_html=True)



def crear_ranking_torneo(temporada):
    """Clasificación MCR de un torneo concreto (valor exacto de partidas.temporada)."""
    temporada_seleccionada = str(temporada).strip().casefold()
    df = datos[
        (datos["tipo_juego"] == "MCR") &
        (datos["temporada"].fillna("").astype(str).str.strip().str.casefold() == temporada_seleccionada)
    ].copy()
    if df.empty:
        return pd.DataFrame()

    # Una fila por jugador y partida para evitar sumar resultados duplicados.
    df = df.drop_duplicates(subset=["partida_id", "jugador_id"]).copy()
    df["posicion"] = pd.to_numeric(df["posicion"], errors="coerce")
    df["puntuacion"] = pd.to_numeric(df["puntuacion"], errors="coerce").fillna(0)
    # El torneo también distingue mesas de 4 y 5 jugadores.
    df["JugadoresPartida"] = df.groupby("partida_id")["jugador_id"].transform("nunique")
    puntos_4_jugadores = {1: 4, 2: 2, 3: 1, 4: 0}
    puntos_5_jugadores = {1: 4, 2: 2, 3: 1, 4: 0.5, 5: 0}

    df["Puntos"] = df["posicion"].map(puntos_4_jugadores)
    mascara_5_jugadores = df["JugadoresPartida"] >= 5
    df.loc[mascara_5_jugadores, "Puntos"] = (
        df.loc[mascara_5_jugadores, "posicion"].map(puntos_5_jugadores)
    )
    df["Puntos"] = df["Puntos"].fillna(0)

    ranking = (
        df.groupby(["jugador_id", "nombre_jugador"], as_index=False)
        .agg(
            Puntos=("Puntos", "sum"),
            Minipuntos=("puntuacion", "sum"),
            Partidas=("partida_id", "nunique"),
        )
    )
    ranking["Puntos"] = ranking["Puntos"].round(1)
    ranking["Minipuntos"] = ranking["Minipuntos"].round().astype(int)
    ranking = ranking.sort_values(
        ["Puntos", "Minipuntos", "nombre_jugador"],
        ascending=[False, False, True], kind="mergesort"
    ).reset_index(drop=True)
    ranking["Posición"] = ranking.index + 1
    return ranking


def mostrar_ranking_torneo(temporada):
    ranking = crear_ranking_torneo(temporada)
    if ranking.empty:
        st.info(f"No hay resultados MCR para {temporada}.")
        return

    st.markdown(
        f'<div style="font-size:.95rem;font-weight:800;margin:8px 0 7px 2px;">Ranking · {html.escape(str(temporada))} · Puntos y minipuntos</div>',
        unsafe_allow_html=True
    )
   

    filas = []
    movil = es_dispositivo_movil()
    if movil:
        filas.append(
            '<div class="torneo-mobile-header"><div style="text-align:center">POS.</div><div>JUGADOR</div><div style="text-align:center">PUNTOS</div><div style="text-align:right">MINIP.</div></div>'
        )
        for _, fila in ranking.iterrows():
            pos = int(fila["Posición"])
            jugador_id = urllib.parse.quote(str(fila["jugador_id"]), safe="")
            nombre_base = str(fila["nombre_jugador"]).strip()
            nombre = html.escape(f"{nombre_base} ({int(fila['Partidas'])} part.)")
            filas.append(
                f'<a class="torneo-mobile-row" href="?jugador_id={jugador_id}"><div class="torneo-num">{pos}</div><div class="torneo-mobile-name">{nombre}</div><div class="torneo-val">{formatear_puntos(fila["Puntos"])}</div><div class="torneo-val">{int(fila["Minipuntos"])}</div></a>'
            )
        st.markdown('<div class="torneo-ranking">' + ''.join(filas) + '</div>', unsafe_allow_html=True)
        return

    filas.append(
        '<div class="torneo-header"><div style="text-align:center">Pos.</div><div>Jugador</div><div style="text-align:center">Puntos</div><div style="text-align:center">Minipuntos</div></div>'
    )
    for _, fila in ranking.iterrows():
        pos = int(fila["Posición"])
        jugador_id = urllib.parse.quote(str(fila["jugador_id"]), safe="")
        nombre_base = str(fila["nombre_jugador"]).strip()
        nombre = html.escape(f"{nombre_base} ({int(fila['Partidas'])} part.)")
        filas.append(
            f'<div class="torneo-row"><div class="torneo-num">{pos}</div><div><a class="torneo-player" href="?jugador_id={jugador_id}">{nombre}</a></div><div class="torneo-val">{formatear_puntos(fila["Puntos"])}</div><div class="torneo-val">{int(fila["Minipuntos"])}</div></div>'
        )
    st.markdown('<div class="torneo-ranking">' + ''.join(filas) + '</div>', unsafe_allow_html=True)

def mostrar_ranking(tipo_juego, temporada, segundo_ranking=False):
    # Los torneos MCR usan una clasificación especial, pero siempre
    # filtrada por el nombre completo de la temporada seleccionada.
    es_caso_torneo = tipo_juego == "MCR" and "torneo" in str(temporada).strip().casefold()

    if es_caso_torneo:
        if not segundo_ranking:
            mostrar_ranking_torneo(temporada)
        return
        

    ranking = crear_ranking(tipo_juego, temporada) 
    if ranking.empty: 
        st.info(f"No hay datos de {tipo_juego} para {temporada}.") 
        return 

    # Guardamos el total de jugadores antes de separar los dos rankings.
    total_jugadores = len(ranking)

    total_partidas = len(
        df_partidas[
            (df_partidas["tipo_juego"] == tipo_juego) &
            (df_partidas["temporada"] == temporada)
        ]["id"].unique()
    )

    # El selector se muestra siempre en el ranking principal de cada
    # combinación juego/temporada, incluso si no hay jugadores con 6+ partidas.
    if not segundo_ranking:
        st.markdown(
            f"""
            <div style="margin-bottom: -5px;">
                <span style="font-weight: 700;">Ordenar ranking por:</span>
                <span style="color:#b40000; font-weight:800;">
                    👥 {total_jugadores} jugadores
                </span>
                <span style="font-weight:700;"> · </span>
                <span style="color:#14532d; font-weight:800;">
                    🎮 {total_partidas} partidas
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

        clave_criterio = f"criterio_{tipo_juego}_{temporada}"
        criterios_disponibles = ["🏆 Puntos", "📈 Winrate", "🎯 Minipuntos"]

        # Evita que una selección antigua ("Media posición") quede guardada
        # en la sesión después de retirar esa opción.
        if st.session_state.get(clave_criterio) not in criterios_disponibles:
            st.session_state[clave_criterio] = "🏆 Puntos"

        criterio = st.radio(
            "Criterio",
            criterios_disponibles,
            index=0,
            horizontal=True,
            label_visibility="collapsed",
            key=clave_criterio
        )
    else:
        criterio = st.session_state.get(
            f"criterio_{tipo_juego}_{temporada}",
            "🏆 Puntos"
        )
        if criterio not in ["🏆 Puntos", "📈 Winrate", "🎯 Minipuntos"]:
            criterio = "🏆 Puntos"

    # Ranking principal: 6 o más partidas. Ranking secundario: 5 o menos.
    if segundo_ranking:
        ranking = ranking[ranking["Partidas"] <= 5].copy()
    else:
        ranking = ranking[ranking["Partidas"] > 5].copy()

    if ranking.empty:
        if segundo_ranking:
            return

        # Si no hay jugadores con más de 5 partidas, mostramos igualmente
        # el aviso y continuamos con el ranking de 5 o menos partidas.
        st.info(f"No hay jugadores con más de 5 partidas en {tipo_juego} · {temporada}.")
        st.markdown('<div style="height:18px;"></div>', unsafe_allow_html=True)
        mostrar_ranking(tipo_juego, temporada, segundo_ranking=True)
        return
 
    if criterio == "📈 Winrate": 
        columna_orden = "Winrate" 
        ascendente = False 
    elif criterio == "🏆 Puntos":
        columna_orden = "Puntos"
        ascendente = False
    else:
        columna_orden = "Minipuntos"
        ascendente = False
 
    if tipo_juego == "MCR" and columna_orden == "Puntos":
        ranking = ranking.sort_values(
            ["Puntos", "Minipuntos"],
            ascending=[False, False],
            kind="mergesort"
        ).reset_index(drop=True)
    else:
        ranking = ranking.sort_values(
            columna_orden,
            ascending=ascendente,
            kind="mergesort"
        ).reset_index(drop=True) 
    ranking["Posición"] = ranking.index + 1 
 
    nombre_valor = limpiar_criterio(criterio) 
 
    titulo_ranking = (
        f"Ranking con 5 o menos partidas · {nombre_valor}"
        if segundo_ranking
        else f"Ranking con más de 5 partidas (6 o más) · {nombre_valor}"
    )

    st.markdown(
        f'<div style="font-size:.92rem;font-weight:800;margin:8px 0 7px 2px;">{titulo_ranking}</div>',
        unsafe_allow_html=True
    )
 
    # ===================================================== 
    # MÓVIL: TABLA HTML COMPLETA EN UNA SOLA FILA POR JUGADOR 
    # No usamos st.button ni st.columns aquí. 
    # ===================================================== 
    if es_dispositivo_movil(): 
        filas_html = [ 
            f'''<div class="mobile-ranking-header"> 
                    <div style="text-align:center;">POS.</div> 
                    <div>JUGADOR</div> 
                    <div style="text-align:right;">{"PUNTOS" if tipo_juego == "MCR" else nombre_valor.upper()}</div> 
                </div>''' 
        ] 
 
        for _, fila in ranking.iterrows(): 
            posicion = int(fila["Posición"]) 
            jugador_id = str(fila["jugador_id"]) 
            nombre_base = str(fila["nombre_jugador"]).strip()[:15]
            nombre = html.escape(f"{nombre_base} ({int(fila['Partidas'])} part.)")
 
            if tipo_juego == "MCR":
                valor = f"{formatear_puntos(fila['Puntos'])} ({int(fila['Minipuntos'])})"
            elif columna_orden == "Winrate":
                valor = f"{float(fila['Winrate']):.1f}%"
            elif columna_orden == "Minipuntos":
                valor = f"{int(fila['Minipuntos'])}"
            else:
                valor = f"{formatear_puntos(fila['Puntos'])}"
 
            if posicion == 1: 
                simbolo = "🥇" 
            elif posicion == 2: 
                simbolo = "🥈" 
            elif posicion == 3: 
                simbolo = "🥉" 
            else: 
                simbolo = str(posicion) 
 
            # El ID se codifica para que cualquier UUID/valor especial sea seguro en la URL. 
            jugador_url = urllib.parse.quote(jugador_id, safe="") 
 
            filas_html.append( 
                f'''<a class="mobile-ranking-row" href="?jugador_id={jugador_url}"> 
                        <div class="mobile-pos">{simbolo}</div> 
                        <div class="mobile-name">{nombre}</div> 
                        <div class="mobile-value">{valor}</div> 
                    </a>''' 
            ) 
 
        st.markdown( 
            '<div class="mobile-ranking">' + ''.join(filas_html) + '</div>', 
            unsafe_allow_html=True 
        ) 
        if not segundo_ranking:
            st.markdown('<div style="height:18px;"></div>', unsafe_allow_html=True)
            mostrar_ranking(tipo_juego, temporada, segundo_ranking=True)
        return 
 
    # ===================================================== 
    # ESCRITORIO: TABLA COMPLETA 
    # ===================================================== 
    filas_html = [ 
        '''<div class="ranking-header"> 
            <div style="text-align:center;">Pos.</div> 
            <div>Jugador</div> 
            <div style="text-align:center;">Puntos</div> 
            <div style="text-align:center;">Part.</div> 
            <div style="text-align:center;">Gan.</div> 
            <div style="text-align:center;">Winrate</div> 
            <div style="text-align:center;">Media</div> 
            <div style="text-align:center;">Máx.</div> 
            <div style="text-align:center;">Media pos.</div> 
        </div>''' 
    ] 
 
    for _, fila in ranking.iterrows(): 
        posicion = int(fila["Posición"]) 
        jugador_id = str(fila["jugador_id"]) 
        nombre_base = str(fila["nombre_jugador"]).strip()
        partidas = int(fila["Partidas"])
        nombre = html.escape(f"{nombre_base} ({partidas})")
        puntos = formatear_puntos(fila["Puntos"])
        minipuntos = int(fila["Minipuntos"])
        puntos_mostrados = f"{puntos} ({minipuntos})" if tipo_juego == "MCR" else puntos
        ganadas = int(fila["Ganadas"]) 
        winrate = float(fila["Winrate"]) 
        media = float(fila["Media"]) 
        maxima = int(fila["PuntuacionMaxima"]) 
        media_pos = float(fila["MediaPosicion"]) 
        jugador_url = urllib.parse.quote(jugador_id, safe="") 
 
        filas_html.append( 
            f'''<div class="ranking-row"> 
                <div class="ranking-cell ranking-position">{posicion}</div> 
                <div class="ranking-cell"> 
                    <a class="ranking-player-link" href="?jugador_id={jugador_url}">{nombre}</a> 
                </div> 
                <div class="ranking-cell ranking-value">{puntos_mostrados}</div> 
                <div class="ranking-cell ranking-value">{partidas}</div> 
                <div class="ranking-cell ranking-value">{ganadas}</div> 
                <div class="ranking-cell ranking-value">{winrate:.1f}%</div> 
                <div class="ranking-cell ranking-value">{media:.1f}</div> 
                <div class="ranking-cell ranking-value">{maxima}</div> 
                <div class="ranking-cell ranking-value">{media_pos:.2f}</div> 
            </div>''' 
        ) 
 
    st.markdown( 
        '<div class="ranking-box">' + ''.join(filas_html) + '</div>', 
        unsafe_allow_html=True 
    ) 

    if not segundo_ranking:
        st.markdown('<div style="height:18px;"></div>', unsafe_allow_html=True)
        mostrar_ranking(tipo_juego, temporada, segundo_ranking=True)
 
if st.session_state.jugador_seleccionado is not None: 
    mostrar_ficha(st.session_state.jugador_seleccionado) 
    st.stop() 
if os.path.exists(RUTA_LOGO): 
    import base64 
    with open(RUTA_LOGO, "rb") as archivo_logo: 
        logo_base64 = base64.b64encode(archivo_logo.read()).decode() 
    logo_html = f'<img src="data:image/png;base64,{logo_base64}" style="width:100%;height:auto;display:block;">' 
else: 
    logo_html = '<div style="font-size:2.2rem;text-align:center;">🀄</div>' 
 
st.markdown( 
    f'''<div class="main-header"> 
        <div class="main-header-logo">{logo_html}</div> 
        <div class="main-header-title"> 
            <div style="font-size:2rem;line-height:1.08;font-weight:800;color:#151515;">Liga Mahjong Madrid</div> 
            <div class="main-header-subtitle">Ranking de jugadores · MCR y RIICHI</div> 
        </div> 
    </div>''', 
    unsafe_allow_html=True 
) 
temporadas = obtener_temporadas() 
if not temporadas: 
    st.warning("No se han encontrado temporadas en la tabla de partidas.") 
    st.stop() 
tab_mcr, tab_riichi = st.tabs(["🀄 MCR", "🀄 RIICHI"]) 
with tab_mcr: 
    tabs_mcr = st.tabs(temporadas) 
    for temporada, tab_temporada in zip(temporadas, tabs_mcr): 
        with tab_temporada: 
            st.subheader(temporada) 
            mostrar_ranking("MCR", temporada) 
with tab_riichi: 
    tabs_riichi = st.tabs(temporadas) 
    for temporada, tab_temporada in zip(temporadas, tabs_riichi): 
        with tab_temporada: 
            st.subheader(temporada) 
            mostrar_ranking("RIICHI", temporada)
