import streamlit as st
import streamlit.components.v1 as components
import json
import os
import random
import urllib.parse
from datetime import datetime
from google import genai

st.set_page_config(page_title="ORTIZ BARBERS — Reserva VIP", page_icon="✂️", layout="wide", initial_sidebar_state="expanded")

components.html("""
<script>
const parentDoc = window.parent.document;
if (!parentDoc.getElementById('gold-particles')) {
    const canvas = parentDoc.createElement('canvas');
    canvas.id = 'gold-particles';
    canvas.style.position = 'fixed';
    canvas.style.top = '0';
    canvas.style.left = '0';
    canvas.style.width = '100vw';
    canvas.style.height = '100vh';
    canvas.style.pointerEvents = 'none';
    canvas.style.zIndex = '0';
    parentDoc.body.appendChild(canvas);
    const ctx = canvas.getContext('2d');
    let w = canvas.width = window.parent.innerWidth;
    let h = canvas.height = window.parent.innerHeight;
    window.parent.addEventListener('resize', () => { w = canvas.width = window.parent.innerWidth; h = canvas.height = window.parent.innerHeight; });
    const particles = Array.from({length: 65}, () => ({ x: Math.random() * w, y: Math.random() * h, r: Math.random() * 2.4 + 0.7, vx: (Math.random() - 0.5) * 0.35, vy: -(Math.random() * 0.55 + 0.15), alpha: Math.random() * 0.6 + 0.2 }));
    function draw() {
        ctx.clearRect(0, 0, w, h);
        for (let p of particles) {
            ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(212, 175, 55, ${p.alpha})`;
            ctx.shadowBlur = 8; ctx.shadowColor = '#F59E0B'; ctx.fill();
            p.x += p.vx; p.y += p.vy;
            if (p.y < -10) { p.y = h + 10; p.x = Math.random() * w; }
            if (p.x < -10) p.x = w + 10; if (p.x > w + 10) p.x = -10;
        }
        requestAnimationFrame(draw);
    }
    draw();
}
setInterval(() => {
    [window.parent.document, window.top.document].forEach(doc => {
        if (!doc) return;
        doc.querySelectorAll('[data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"], [data-testid="manage-app-button"], .viewerBadge_container__1QSob, [class^="viewerBadge_"], a[href*="streamlit.io"]').forEach(el => {
            el.style.setProperty('display', 'none', 'important');
        });
    });
}, 350);
</script>
""", height=0)

st.markdown("""
<style>
@import url('https://googleapis.com');
@keyframes goldShimmer { 0% { background-position: -200% center; } 100% { background-position: 200% center; } }
@keyframes heroPulse { 0%, 100% { box-shadow: 0 14px 38px rgba(212, 175, 55, 0.25); } 50% { box-shadow: 0 20px 55px rgba(212, 175, 55, 0.52); } }
@keyframes floatCard { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-5px); } }

[data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"], [data-testid="manage-app-button"],
#MainMenu, footer, .viewerBadge_container__1QSob, [class^="viewerBadge_"], a[href*="streamlit.io"] {
    display: none !important; visibility: hidden !important; height: 0 !important;
}
[data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {
    display: flex !important; visibility: visible !important; height: auto !important; z-index: 999999 !important;
}

.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background: radial-gradient(circle at 50% 0%, #1C170D 0%, #0A0A0A 55%, #050505 100%) !important;
    color: #F9FAFB !important;
    font-family: 'Montserrat', sans-serif !important;
}
[data-testid="stSidebar"] { background: #080808 !important; border-right: 2.5px solid #D4AF37 !important; }
[data-testid="stSidebar"] * { color: #F9FAFB !important; }
label, p, span, h1, h2, h3, h4 { color: #F9FAFB !important; }
input, select, textarea { background-color: #141414 !important; color: #FFFFFF !important; border: 1.5px solid #D4AF37 !important; border-radius: 12px !important; }

[data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stChatInputContainer"] {
    background: rgba(10, 10, 10, 0.96) !important;
    border-top: 1.5px solid #D4AF37 !important;
}
[data-testid="stChatInput"] { background-color: #161616 !important; border: 2px solid #D4AF37 !important; border-radius: 16px !important; }
[data-testid="stChatInput"] textarea { background-color: #161616 !important; color: #FFFFFF !important; font-weight: 600 !important; }
[data-testid="stChatInputSubmitButton"] { background-color: #D4AF37 !important; color: #0A0A0A !important; border-radius: 12px !important; }

[data-testid="stChatMessage"] { background: #141414 !important; border: 1.5px solid #2E2614 !important; border-left: 4px solid #D4AF37 !important; border-radius: 16px !important; padding: 14px 18px !important; margin-bottom: 10px !important; }

.barber-hero { position: relative; z-index: 1; background: linear-gradient(135deg, #0A0A0A 0%, #1F180A 55%, #0A0A0A 100%); border: 2.5px solid #D4AF37; border-radius: 24px; padding: 2rem 2.2rem; margin-bottom: 1.2rem; animation: heroPulse 4s infinite ease-in-out; text-align: center; }
.barber-badge { display: inline-block; background: rgba(212, 175, 55, 0.16); border: 1.5px solid #D4AF37; color: #FDE68A !important; font-size: 0.78rem; font-weight: 800; padding: 5px 16px; border-radius: 999px; letter-spacing: 0.16em; text-transform: uppercase; margin-bottom: 10px; }
.barber-title { font-family: 'Cinzel', serif !important; font-size: clamp(2.1rem, 4.8vw, 3.5rem); font-weight: 900; letter-spacing: 0.18em; color: #D4AF37 !important; text-shadow: 0 0 24px rgba(212, 175, 55, 0.45); margin: 0 0 6px 0; }
.barber-sub { font-size: 0.98rem; color: #D1D5DB !important; letter-spacing: 0.06em; margin: 0; }

.srv-card { position: relative; z-index: 1; background: #121212; border: 1.5px solid #2C2412; border-top: 4px solid #D4AF37; border-radius: 18px; padding: 18px; margin-bottom: 14px; box-shadow: 0 10px 26px rgba(0,0,0,0.45); animation: floatCard 4s ease-in-out infinite; }
.srv-name { font-weight: 800; font-size: 1.06rem; color: #FFFFFF !important; text-transform: uppercase; letter-spacing: 0.05em; }
.srv-price { font-weight: 900; font-size: 1.32rem; color: #D4AF37 !important; margin-top: 4px; }
.srv-desc { font-size: 0.82rem; color: #9CA3AF !important; margin-top: 6px; }
.ticket-gold { background: linear-gradient(135deg, #1F180A 0%, #2C210D 100%); border: 2px dashed #D4AF37; border-radius: 18px; padding: 16px; margin-bottom: 14px; }

div.stButton > button { background: linear-gradient(90deg, #B8860B, #F5D061, #D4AF37) !important; background-size: 200% auto !important; animation: goldShimmer 3.5s linear infinite !important; color: #0A0A0A !important; font-weight: 900 !important; text-transform: uppercase !important; letter-spacing: 0.08em !important; border: none !important; border-radius: 13px !important; padding: 12px 16px !important; box-shadow: 0 6px 20px rgba(212, 175, 55, 0.3) !important; }
div.stButton > button:hover { transform: translateY(-2px) scale(1.02) !important; box-shadow: 0 10px 28px rgba(212, 175, 55, 0.55) !important; }
div.stButton > button p, div.stButton > button span { color: #0A0A0A !important; font-weight: 900 !important; }
</style>
""", unsafe_allow_html=True)

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
ARCHIVO_CITAS = "citas_ortiz.json"
WHATSAPP_BARBER = "569" + "37385138"

SERVICIOS_BARBER = {
    "Corte Clásico / Degradado (Fade)": 14000,
    "Corte + Barba VIP & Toalla Caliente": 20000,
    "Perfilado de Barba & Ritual Vapor": 9000,
    "Visos / Iluminación Profesional": 60000,
    "Tintura / Platinado Full Color": 60000,
    "Diseño de Cejas & Limpieza Facial": 6000
}

BLOQUES_HORARIOS = ["10:00", "10:45", "11:30", "12:15", "13:00", "15:00", "15:45", "16:30", "17:15", "18:00", "18:45", "19:30", "20:15"]

def cargar_citas():
    if os.path.exists(ARCHIVO_CITAS):
        with open(ARCHIVO_CITAS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_citas(lista):
    with open(ARCHIVO_CITAS, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=2)

html_barber_banner = """
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:sans-serif;}
@keyframes marq{0%{transform:translateX(0);}100%{transform:translateX(-50%);}}
.box{position:relative;width:100%;height:300px;border-radius:24px;overflow:hidden;border:3px solid #D4AF37;background:#080808;margin-bottom:12px;}
.sl{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:24px;text-align:center;opacity:0;transform:scale(0.96);transition:all 0.75s ease;}
.sl.on{opacity:1;transform:scale(1);}
.tag{color:#FDE68A;font-size:13px;font-weight:900;letter-spacing:4px;border:1.5px solid #D4AF37;padding:5px 18px;border-radius:99px;margin-bottom:12px;}
.t1{font-size:50px;font-weight:900;letter-spacing:10px;color:#D4AF37;}
.t2{color:#E5E7EB;font-size:16px;font-weight:800;letter-spacing:3px;margin-top:8px;}
.pill{display:inline-block;background:linear-gradient(90deg,#B8860B,#F5D061,#D4AF37);color:#080808;font-size:18px;font-weight:900;padding:10px 28px;border-radius:99px;margin-top:16px;}
.bar{background:#080808;border-top:3px solid #D4AF37;border-bottom:3px solid #D4AF37;border-radius:12px;padding:14px 0;overflow:hidden;white-space:nowrap;}
.trk{display:inline-block;animation:marq 16s linear infinite;color:#D4AF37;font-size:15px;font-weight:900;letter-spacing:5px;}
</style>
<div class="box">
  <div class="sl on" style="background:radial-gradient(circle at 50% 30%,#2E230D,#080808 75%);"><div class="tag">★ BARBERÍA DE ALTA GAMA • RESERVAS 24/7</div><div class="t1">ORTIZ BARBERS</div><div class="t2">PRECISION FADE • RITUAL DE BARBA • COLORIMETRÍA</div><div class="pill">CORTE $14.000 • VISOS & TINTURA $60.000</div></div>
  <div class="sl" style="background:radial-gradient(circle at 20% 50%,#36280C,#080808 75%);"><div class="tag">★ AGENDA AUTOMÁTICA SIN ESPERAS</div><div class="t1">ESTILO VIP</div><div class="t2">ELIGE TU BLOQUE EN 1 CLIC Y RECIBE TU PASE DIGITAL</div><div class="pill">ATENCIÓN PERSONALIZADA DE PRIMER NIVEL</div></div>
  <div class="sl" style="background:radial-gradient(circle at 80% 50%,#2B200A,#080808 75%);"><div class="tag">★ ESPECIALISTAS EN COLOR Y DEGRADADOS</div><div class="t1">VISOS & TINTURA</div><div class="t2">PLATINADOS, REFLEJOS Y RECONSTRUCCIÓN CAPILAR</div><div class="pill">RESERVA TU HORA AHORA MISMO</div></div>
</div>
<div class="bar"><div class="trk">✂ ORTIZ BARBERS • CORTE $14.000 • VISOS $60.000 • TINTURA $60.000 • BARBA VIP • ORTIZ BARBERS • CORTE $14.000 • VISOS $60.000 • TINTURA $60.000 • BARBA VIP • </div></div>
<script>let i=0;const s=document.querySelectorAll('.sl');setInterval(()=>{s[i].classList.remove('on');i=(i+1)%s.length;s[i].classList.add('on');},3400);</script>
"""
components.html(html_barber_banner, height=370)

citas = cargar_citas()
if "mensajes" not in st.session_state:
    st.session_state.mensajes = [{"role": "assistant", "content": "¡Qué tal! Bienvenido a **ORTIZ BARBERS** ✂️. Escribe abajo (presiona **Enter**) o toca un botón rápido para agendar tu corte (**$14.000**), visos o tintura (**$60.000**) al instante."}]
if "ultimo_ticket" not in st.session_state:
    st.session_state.ultimo_ticket = None

tab_chat, tab_express, tab_servicios, tab_admin = st.tabs([
    "💬 RECEPCIÓN IA VIP",
    "📅 RESERVA EXPRESS 1-CLIC",
    "✂️ SERVICIOS Y PACKS",
    "📊 PANEL DUEÑO"
])

with tab_chat:
    col_chat, col_agenda = st.columns([2.1, 1.15])
    with col_chat:
        b1, b2, b3 = st.columns(3)
        b4, b5, b6 = st.columns(3)
        prompt_rapido = None
        if b1.button("✂️ Agendar Corte ($14k)", use_container_width=True):
            prompt_rapido = "Quiero agendar un Corte Clásico / Degradado de $14.000"
        if b2.button("✨ Visos / Tintura ($60k)", use_container_width=True):
            prompt_rapido = "Quiero agendar Visos o Tintura de $60.000"
        if b3.button("💰 Lista de precios", use_container_width=True):
            prompt_rapido = "¿Cuáles son todos los servicios y precios de Ortiz Barbers?"
        if b4.button("🕒 Horas libres hoy", use_container_width=True):
            prompt_rapido = "¿Qué horas tienen disponibles hoy y mañana?"
        if b5.button("👑 Corte + Barba VIP", use_container_width=True):
            prompt_rapido = "¿Qué incluye el pack Corte + Barba VIP de $20.000?"
        if b6.button("❌ Cancelar hora", use_container_width=True):
            prompt_rapido = "Necesito cancelar o mover mi hora agendada"

        for msg in st.session_state.mensajes:
            avatar = "✂️" if msg["role"] == "assistant" else "👤"
            with st.chat_message(msg["role"], avatar=avatar):
                st.markdown(msg["content"])

        entrada_usuario = st.chat_input("Escribe tu mensaje aquí y presiona Enter...")
        texto_final = prompt_rapido or entrada_usuario

        if texto_final:
            st.session_state.mensajes.append({"role": "user", "content": texto_final})
            with st.chat_message("user", avatar="👤"):
                st.markdown(texto_final)

            ahora_chile = datetime.now().strftime("%Y-%m-%d %H:%M")
            horas_ocupadas = "\n".join([f"- {c['fecha']} {c['hora']} ({c['cliente']} - {c['servicio']})" for c in citas]) or "Ninguna todavía."
            instrucciones = f"Eres el asistente VIP de ORTIZ BARBERS en Chile. Fecha y hora actual: {ahora_chile}. Servicios: Corte Clásico / Degradado ($14.000), Corte + Barba VIP ($20.000), Perfilado de Barba ($9.000), Visos / Iluminación ($60.000), Tintura / Platinado ($60.000), Diseño de Cejas ($6.000). Horario: Lunes a Sábado 10:00 a 21:00. Horas ocupadas (PROHIBIDO repetir fecha y hora):\n{horas_ocupadas}\n\nReglas: 1) Para reservar pide Nombre, Servicio, Fecha (YYYY-MM-DD) y Hora (HH:MM). 2) Verifica que no choque. 3) Cuando confirme todo y esté libre, confirma y agrega al final exacto una línea: RESERVA_OK|Nombre|Servicio|YYYY-MM-DD|HH:MM 4) Si pide cancelar con al menos 30 min de anticipación respecto a {ahora_chile}, agrega al final: CANCELAR_OK|Nombre|YYYY-MM-DD|HH:MM"
            historial_txt = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.mensajes[-6:]])
            with st.spinner("Revisando sillones disponibles..."):
                try:
                    resp = client.models.generate_content(model="gemini-3.5-flash-lite", contents=f"{instrucciones}\n\nConversación:\n{historial_txt}")
                    respuesta_ia = resp.text
                except Exception:
                    try:
                        resp = client.models.generate_content(model="gemini-3.8-flash", contents=f"{instrucciones}\n\nConversación:\n{historial_txt}")
                        respuesta_ia = resp.text
                    except Exception:
                        respuesta_ia = "Disculpa, nuestro sistema está saturado. Escríbenos directo al WhatsApp +56 9 3738 5138."

            lineas = respuesta_ia.splitlines()
            texto_limpio = []
            for l in lineas:
                if l.startswith("RESERVA_OK|"):
                    partes = l.split("|")
                    if len(partes) == 5:
                        _, cli, srv, fec, hor = partes
                        cod = f"ORT-{random.randint(1000, 9999)}"
                        nueva_cita = {"codigo": cod, "cliente": cli.strip(), "servicio": srv.strip(), "fecha": fec.strip(), "hora": hor.strip(), "precio": SERVICIOS_BARBER.get(srv.strip(), 14000)}
                        citas.append(nueva_cita)
                        guardar_citas(citas)
                        st.session_state.ultimo_ticket = nueva_cita
                        st.toast(f"✅ Sillón reservado • Pase {cod}")
                elif l.startswith("CANCELAR_OK|"):
                    partes = l.split("|")
                    if len(partes) == 4:
                        _, cli, fec, hor = partes
                        citas = [c for c in citas if not (cli.strip().lower() in c["cliente"].lower() and c["fecha"] == fec.strip())]
                        guardar_citas(citas)
                        st.toast("🗑️ Reserva cancelada")
                else:
                    texto_limpio.append(l)

            msg_final = "\n".join(texto_limpio).strip()
            st.session_state.mensajes.append({"role": "assistant", "content": msg_final})
            with st.chat_message("assistant", avatar="✂️"):
                st.markdown(msg_final)

                with col_agenda:
        if st.session_state.ultimo_ticket:
            tk = st.session_state.ultimo_ticket
            st.markdown(f'<div class="ticket-gold"><div style="color:#D4AF37;font-weight:900;font-size:0.85rem;">👑 PASE VIP DE RESERVA</div><div style="font-size:1.35rem;font-weight:900;color:#FFFFFF;margin:4px 0;">{tk["codigo"]}</div><div><strong>Cliente:</strong> {tk["cliente"]}</div><div><strong>Servicio:</strong> {tk["servicio"]}</div><div><strong>Fecha y Hora:</strong> {tk["fecha"]} • {tk["hora"]} hrs</div></div>', unsafe_allow_html=True)

        st.markdown("### 📋 Sillones Agendados")
        if not citas:
            st.info("Aún no hay horas tomadas. Reserva en el chat o en la pestaña Express.")
        else:
            for c in citas:
                st.markdown(f'<div style="background:#141414;border-left:5px solid #D4AF37;padding:12px 14px;border-radius:12px;margin-bottom:10px;"><strong>{c["fecha"]} • {c["hora"]} hrs</strong> <span style="float:right;color:#D4AF37;font-weight:900;">{c.get("codigo", "VIP")}</span><br><span style="color:#FDE68A;font-weight:800;">{c["cliente"]}</span> — {c["servicio"]}</div>', unsafe_allow_html=True)

        st.divider()
        link_wsp_barber = "https://wa.me" + WHATSAPP_BARBER + "?text=" + urllib.parse.quote("Hola ORTIZ BARBERS ✂️, quiero confirmar mi reserva VIP.")
        st.link_button("📲 Enviar pase por WhatsApp", link_wsp_barber, use_container_width=True)

with tab_express:
    st.markdown("### 📅 Reserva Express 1-Clic (Elige Fecha y Bloque Disponible)")
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        cli_exp = st.text_input("Tu Nombre o Apodo", placeholder="Ej: Matías González")
    with col_f2:
        srv_exp = st.selectbox("Servicio", list(SERVICIOS_BARBER.keys()))
    with col_f3:
        fec_exp = st.date_input("Fecha", min_value=datetime.today()).strftime("%Y-%m-%d")

    ocupadas_hoy = [c["hora"] for c in citas if c["fecha"] == fec_exp]
    st.markdown(f"#### Bloques para el `{fec_exp}` (🟢 Disponible • 🔴 Ocupado):")
    grid_h = st.columns(5)
    for idx, bloque in enumerate(BLOQUES_HORARIOS):
        with grid_h[idx % 5]:
            if bloque in ocupadas_hoy:
                st.button(f"🔴 {bloque} Ocupado", key=f"occ_{bloque}", disabled=True, use_container_width=True)
            else:
                if st.button(f"🟢 {bloque} Reservar", key=f"free_{bloque}", use_container_width=True):
                    if cli_exp.strip():
                        cod = f"ORT-{random.randint(1000, 9999)}"
                        nueva = {"codigo": cod, "cliente": cli_exp.strip(), "servicio": srv_exp, "fecha": fec_exp, "hora": bloque, "precio": SERVICIOS_BARBER[srv_exp]}
                        citas.append(nueva)
                        guardar_citas(citas)
                        st.session_state.ultimo_ticket = nueva
                        st.success(f"✅ ¡Sillón reservado! Pase {cod} • {cli_exp} el {fec_exp} a las {bloque} hrs.")
                        st.rerun()
                    else:
                        st.warning("⚠️ Escribe primero tu nombre arriba.")

with tab_servicios:
    st.markdown("### ✂️ Carta Oficial de Servicios — ORTIZ BARBERS")
    cols_srv = st.columns(3)
    for i, (nombre_s, precio_s) in enumerate(SERVICIOS_BARBER.items()):
        with cols_srv[i % 3]:
            st.markdown(f'<div class="srv-card"><div class="srv-name">{nombre_s}</div><div class="srv-price">${precio_s:,} CLP</div><div class="srv-desc">Atención personalizada • Productos profesionales de alta gama.</div></div>'.replace(",", "."), unsafe_allow_html=True)

with tab_admin:
    st.markdown("### 📊 Panel del Dueño — ORTIZ BARBERS")
    clave_ger = st.text_input("Clave de Dueño (Demo: ortiz2026)", type="password", key="clave_tab_ortiz")
    if clave_ger == "ortiz2026":
        total_ingresos = sum([c.get("precio", 14000) for c in citas])
        m1, m2, m3 = st.columns(3)
        m1.markdown(f'<div class="srv-card" style="text-align:center;"><div class="srv-desc">RESERVAS ACTIVAS</div><div class="srv-price" style="font-size:2rem;">{len(citas)}</div></div>', unsafe_allow_html=True)
        m2.markdown(f'<div class="srv-card" style="text-align:center;"><div class="srv-desc">CAJA PROYECTADA</div><div class="srv-price" style="font-size:2rem;">${total_ingresos:,} CLP</div></div>'.replace(",", "."), unsafe_allow_html=True)
        m3.markdown('<div class="srv-card" style="text-align:center;"><div class="srv-desc">RECEPCIÓN IA</div><div class="srv-price" style="font-size:2rem;">24/7 ONLINE</div></div>', unsafe_allow_html=True)
        st.write("")
        if citas:
            for idx_c, c in enumerate(citas):
                ca1, ca2 = st.columns([4, 1])
                ca1.write(f"**{c.get('codigo', 'ORT')}** | {c['fecha']} {c['hora']} hrs — **{c['cliente']}** ({c['servicio']})")
                if ca2.button("Eliminar", key=f"adm_del_{idx_c}"):
                    citas.pop(idx_c)
                    guardar_citas(citas)
                    st.rerun()
    else:
        st.info("🔒 Ingresa la clave `ortiz2026` para ver las ganancias del día y administrar la agenda.")

with st.sidebar:
    st.markdown("## ✂️ ORTIZ BARBERS")
    st.caption("Sistema de Reservas VIP • 24/7")
    st.divider()
    if st.button("🧹 Limpiar Chat (Modo Demo)", use_container_width=True):
        st.session_state.mensajes = [
            {"role": "assistant", "content": "¡Qué tal! Bienvenido a **ORTIZ BARBERS** ✂️. ¿Qué servicio deseas agendar hoy?"}
        ]
        st.session_state.ultimo_ticket = None
        st.rerun()
