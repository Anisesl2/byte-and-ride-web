from pathlib import Path
import shutil
p=Path('app.py')
s=p.read_text(encoding='utf-8')
marker='# FAMILYBIKE_EDITORIAL_V1'
if marker in s: raise SystemExit('El diseño ya está instalado.')
a='# MENÚ PRINCIPAL FAMILY BIKE\n# =========================================================\n'
b='    st.markdown(\'<div class="fb-home-heading">EXPLORA RUTAS EN MOTO</div>\', unsafe_allow_html=True)'
start=s.index(a)+len(a); end=s.index(b,start)
new='''
# FAMILYBIKE_EDITORIAL_V1
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&display=swap');
.stApp:has(.st-key-fb_editorial_nav), .stApp:has(.st-key-fb_editorial_nav) [data-testid="stMain"], .stApp:has(.st-key-fb_editorial_nav) [data-testid="stMainBlockContainer"] {background:#f3efe4!important;color:#19192b!important;}
.stApp:has(.st-key-fb_editorial_nav) [data-testid="stMainBlockContainer"] {max-width:1600px!important;}
.stApp:has(.st-key-fb_editorial_nav) :is(p,span,label,div,h1,h2,h3,h4,small,strong) {color:#19192b!important;-webkit-text-fill-color:#19192b!important;}
.stApp:has(.st-key-fb_editorial_nav) :is(h1,h2,h3,.section-title,.fb-home-heading,.route-name) {font-family:Oswald,'Barlow Condensed',sans-serif!important;font-weight:700!important;text-transform:uppercase;}
.stApp:has(.st-key-fb_editorial_nav) .section-title {font-size:clamp(32px,5vw,60px)!important;}
.stApp:has(.st-key-fb_editorial_nav) :is(.route-card,.event-card,.garaje-card,.community-card,.stat-box,.tienda-card) {background:#fff!important;border:1px solid #19192b!important;border-radius:0!important;}
.stApp:has(.st-key-fb_editorial_nav) :is(button,a[data-testid="stLinkButton"]) {background:#19192b!important;border:1px solid #19192b!important;border-radius:0!important;color:#fff!important;-webkit-text-fill-color:#fff!important;}
.stApp:has(.st-key-fb_editorial_nav) :is(button,a[data-testid="stLinkButton"]) :is(p,span,div) {color:#fff!important;-webkit-text-fill-color:#fff!important;}
.stApp:has(.st-key-fb_editorial_nav) :is(input,textarea,[data-baseweb="select"] > div) {background:#fff!important;color:#19192b!important;-webkit-text-fill-color:#19192b!important;border-radius:0!important;}
.stApp:has(.st-key-fb_editorial_nav) [data-testid="stExpander"] {background:#fff!important;border-radius:0!important;}
.stApp .st-key-fb_editorial_nav {background:#19192b!important;padding:18px;border-bottom:8px solid #f58025;}
.stApp .st-key-fb_editorial_nav .fb-brand {color:#fff!important;-webkit-text-fill-color:#fff!important;font:700 30px Oswald,sans-serif;letter-spacing:2px;}
.stApp .st-key-fb_editorial_nav button {border:1px solid #f58025!important;min-height:44px!important;}
.stApp:has(.st-key-fb_editorial_nav) [class*="st-key-fb_editorial_card_"] {background:#fff!important;border:2px solid #19192b!important;border-radius:0!important;box-shadow:7px 7px 0 #19192b;padding:12px!important;margin-bottom:12px;}
.stApp:has(.st-key-fb_editorial_nav) .fb-route-band {background:#19192b!important;color:#fff!important;-webkit-text-fill-color:#fff!important;padding:14px;font:600 24px Oswald,sans-serif;text-transform:uppercase;border-left:5px solid #f58025;}
@media(max-width:700px){.stApp .st-key-fb_editorial_nav [data-testid="stHorizontalBlock"]{flex-wrap:wrap!important}.stApp .st-key-fb_editorial_nav [data-testid="stColumn"]{min-width:42%!important;flex:1 1 42%!important}}
</style>""", unsafe_allow_html=True)
with st.container(key="fb_editorial_nav"):
    st.markdown('<div class="fb-brand">FAMILYBIKE / COMUNIDAD MOTERA</div>', unsafe_allow_html=True)
    accesos = [("Inicio", "menu"), ("Rutas", "rutas"), ("Eventos", "quedadas"), ("Garaje", "garaje"), ("Comunidad", "comunidad"), ("Pegatinas", "grupos")]
    for columna, (titulo, destino) in zip(st.columns(len(accesos)), accesos):
        with columna:
            if destino == "quedadas":
                st.link_button(titulo, FACEBOOK_URL, use_container_width=True)
            elif st.button(titulo, key="editorial_nav_" + destino, use_container_width=True):
                st.session_state["seccion_activa"] = destino
                st.session_state.pop("fb_ruta_elegida", None)
                st.session_state.pop("pegatina_compartida", None)
                st.rerun()
    with st.expander("Más opciones"):
        for titulo, destino in [("Subir mi ruta", "subir"), ("Editar mi perfil", "perfil"), ("Tienda", "tienda"), ("Canales moteros", "canales")] + ([("Administración", "administracion")] if es_admin else []):
            if st.button(titulo, key="editorial_more_" + destino, use_container_width=True):
                if destino == "subir":
                    st.session_state["abrir_propuesta_ruta"] = True
                    destino = "rutas"
                st.session_state["seccion_activa"] = destino
                st.rerun()
        st.link_button("Noticias MotoGP", "https://motomundo.net/category/motogp/", use_container_width=True)

if st.session_state["seccion_activa"] == "menu":
    st.markdown("# NO SOMOS UN GRUPO, SOMOS UNA COMUNIDAD")
    st.markdown("Descubre nuevas carreteras, comparte tus rutas y conecta con otros motoristas.")
'''
s=s[:start]+new+s[end:]
old='with columnas[indice % 3], st.container(border=True):\n\n                mostrar_mapa_ruta(ruta, trazados)'
replacement='with columnas[indice % 3], st.container(border=True, key=f"fb_editorial_card_{indice}"):\n\n                st.markdown(f\'<div class="fb-route-band">{escapar(nombre)}</div>\', unsafe_allow_html=True)\n                mostrar_mapa_ruta(ruta, trazados)'
assert s.count(old)==1
s=s.replace(old,replacement)
start=s.index('                st.markdown(\n                    f"""\n                    <div class="route-card">',s.index(replacement)); end=s.index('                if (',start); s=s[:start]+s[end:]
compile(s,str(p),'exec')
backup=p.with_name('app.antes_editorial.py');
if backup.exists(): raise SystemExit('Ya existe la copia de seguridad; no se ha modificado nada.')
shutil.copy2(p,backup); p.write_text(s,encoding='utf-8'); print('Diseño aplicado. Sintaxis correcta. Copia:',backup)
