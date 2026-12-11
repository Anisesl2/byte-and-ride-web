from pathlib import Path
import sys
p = Path(sys.argv[1] if len(sys.argv)>1 else 'app.py')
s = p.read_text(encoding='utf-8')
changes = [
('        tab_quedadas, tab_noticias, tab_admins, tab_correo,\n','        tab_quedadas, tab_noticias, tab_admins, tab_correo, tab_mural_admin,\n'),
('        "Enviar correo",\n    ])','        "Enviar correo",\n        "Muro de pegatinas",\n    ])'),
('    with tab_correo:\n        panel_admin_comunicados(usuario_id)\n','''    with tab_mural_admin:
        st.markdown("### MODERACIÓN DEL MURO DE PEGATINAS")
        if st.session_state.pop("fb_mural_admin_borrado", False):
            st.success("Pegatina eliminada del muro.")
        try:
            cliente_mural_admin = cliente_admin_comunicados(usuario_id)
            pegatinas_admin = []
            offset_mural_admin = 0
            while True:
                lote_mural_admin = (cliente_mural_admin.table("familybike_mural_pegatinas")
                    .select("id,nombre_grupo").order("id", desc=True)
                    .range(offset_mural_admin, offset_mural_admin + 99).execute()).data or []
                pegatinas_admin.extend(lote_mural_admin)
                if len(lote_mural_admin) < 100:
                    break
                offset_mural_admin += 100
            st.metric("Pegatinas publicadas", len(pegatinas_admin))
            filtro_mural_admin = st.text_input("Buscar grupo motero", key="fb_admin_filtro_mural").strip().casefold()
            opciones_mural_admin = {str(e["id"]): e for e in pegatinas_admin
                if filtro_mural_admin in (e.get("nombre_grupo") or "").casefold()}
            if not opciones_mural_admin:
                st.info("No hay pegatinas que mostrar.")
            else:
                seleccion_mural_admin = st.selectbox("Selecciona una pegatina", list(opciones_mural_admin),
                    format_func=lambda k: f"{opciones_mural_admin[k]['nombre_grupo']} · ID {k}",
                    key="fb_admin_seleccion_mural")
                imagen_admin = (cliente_mural_admin.table("familybike_mural_pegatinas")
                    .select("id,nombre_grupo,imagen_webp").eq("id", seleccion_mural_admin)
                    .limit(1).execute()).data or []
                if imagen_admin:
                    col_imagen_admin, col_accion_admin = st.columns([1, 2])
                    with col_imagen_admin:
                        mostrar_pegatina_mural(imagen_admin[0])
                    with col_accion_admin:
                        confirmar_mural_admin = st.checkbox("Confirmo que quiero eliminar esta pegatina definitivamente",
                            key=f"fb_admin_confirmar_mural_{seleccion_mural_admin}")
                        if st.button("🗑️ ELIMINAR PEGATINA", disabled=not confirmar_mural_admin,
                                     key=f"fb_admin_borrar_mural_{seleccion_mural_admin}"):
                            cliente_borrado_mural = cliente_admin_comunicados(usuario_id)
                            cliente_borrado_mural.table("familybike_mural_me_gusta").delete().eq("pegatina_id", seleccion_mural_admin).execute()
                            borrado_mural = cliente_borrado_mural.table("familybike_mural_pegatinas").delete().eq("id", seleccion_mural_admin).execute()
                            if not borrado_mural.data:
                                raise ValueError("No se ha confirmado el borrado de la pegatina.")
                            cargar_mural_publico.clear()
                            st.session_state["fb_mural_admin_borrado"] = True
                            st.rerun()
        except Exception as error:
            st.error(f"No se ha podido completar la gestión del muro: {error}")

    with tab_correo:
        panel_admin_comunicados(usuario_id)
''')]
for old,new in changes:
    if s.count(old)!=1: raise SystemExit('No se encuentra un bloque unico. No se ha modificado app.py.')
    s=s.replace(old,new,1)
compile(s,str(p),'exec')
backup=p.with_name(p.name+'.bak_mural_admin')
if not backup.exists(): backup.write_bytes(p.read_bytes())
p.write_text(s,encoding='utf-8')
print('OK: panel del muro incorporado y sintaxis comprobada.')
