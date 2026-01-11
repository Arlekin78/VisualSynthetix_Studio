import streamlit as st
import webbrowser
import os
import json 
import subprocess
from fpdf import FPDF # Importamos la librería para PDF

# --- DEFINICIONES DE LENGUAJE ---
LANGUAGES = {
    "Español": {
        "title": "🎬 VisualSynthetix Ultimate Free Studio Pro v3.1",
        "caption": "Estación de Trabajo IA Gratuita Universal | Ingeniería 2026",
        "sidebar_header_1": "1. Motor de IA",
        "sidebar_header_2": "Tu Rostro",
        "sidebar_caption_face": "Kling y Vidu son los mejores para mantener tu identidad.",
        "sidebar_header_3": "Gestión de Proyecto",
        "btn_save_project": "💾 Guardar Progreso",
        "btn_load_project": "📂 Cargar Último Proyecto",
        "sidebar_header_4": "Herramientas Adicionales Gratuitas",
        "btn_music": "🎵 Música GRATIS (Suno AI)",
        "btn_editor": "🎤 Voz & Edición GRATIS (Clipchamp)",
        "tab_generator": "🎥 Generador Video",
        "tab_story": "📖 Asistente Guion",
        "tab_pro": "⚙️ Post-Pro",
        "tab_social": "📲 Social Media",
        "subheader_config": "Configuración de Escena",
        "label_subject": "Protagonista / Sujeto",
        "label_action": "Acción Detallada",
        "expander_aesthetic": "✨ Estética Avanzada y Formato",
        "label_style": "Estilo Visual",
        "label_camera": "Movimiento de Cámara",
        "label_format": "Formato de Video",
        "btn_launch": "🚀 COPIAR Y LANZAR EN WEB GRATUITA",
        "subheader_review": "Laboratorio de Revisión",
        "uploader_review": "Importar video generado",
        "size_text": "Tamaño:",
        "subheader_story": "Planificador de Tomas y Guion Básico IA",
        "btn_generate_script": "Generar Guion Sugerido GRATIS",
        "download_pdf": "Descargar Guion como PDF",
        "subheader_pro": "Post-Producción Local y Sonido",
        "label_consistency": "Consistencia Facial (Solo visualización)",
        "caption_editor": "Usa Clipchamp (gratuito) o DaVinci Resolve para la edición final.",
        "subheader_social": "Generador de Hashtags y Descripción GRATIS",
        "btn_generate_social": "Generar Texto para Redes Sociales",
        "toast_launching": "Abriendo {motor}. ¡Pega tu prompt allá!",
    },
    "English": {
        "title": "🎬 VisualSynthetix Ultimate Free Studio Pro v3.1",
        "caption": "Universal Free AI Workstation | Engineering 2026",
        "sidebar_header_1": "1. AI Engine",
        "sidebar_header_2": "Your Face",
        "sidebar_caption_face": "Kling and Vidu are best for keeping your identity.",
        "sidebar_header_3": "Project Management",
        "btn_save_project": "💾 Save Progress",
        "btn_load_project": "📂 Load Last Project",
        "sidebar_header_4": "Additional Free Tools",
        "btn_music": "🎵 FREE Music (Suno AI)",
        "btn_editor": "🎤 FREE Voice & Editing (Clipchamp)",
        "tab_generator": "🎥 Video Generator",
        "tab_story": "📖 Script Assistant",
        "tab_pro": "⚙️ Post-Pro",
        "tab_social": "📲 Social Media",
        "subheader_config": "Scene Configuration",
        "label_subject": "Protagonist / Subject",
        "label_action": "Detailed Action",
        "expander_aesthetic": "✨ Advanced Aesthetics & Format",
        "label_style": "Visual Style",
        "label_camera": "Camera Movement",
        "label_format": "Video Format",
        "btn_launch": "🚀 COPY AND LAUNCH IN FREE WEB",
        "subheader_review": "Review Lab",
        "uploader_review": "Import generated video",
        "size_text": "Size:",
        "subheader_story": "Shot Planner & Basic Script AI",
        "btn_generate_script": "Generate Suggested Script FREE",
        "download_pdf": "Download Script as PDF",
        "subheader_pro": "Local Post-Production & Sound",
        "label_consistency": "Face Consistency (Visualization only)",
        "caption_editor": "Use Clipchamp (free) or DaVinci Resolve for final editing.",
        "subheader_social": "Hashtag & Description Generator FREE",
        "btn_generate_social": "Generate Social Media Text",
        "toast_launching": "Launching {motor}. Paste your prompt there!",
    }
}

# Inicializar el estado de la sesión para el idioma si no existe
if 'language' not in st.session_state:
    st.session_state.language = "Español"
T = LANGUAGES[st.session_state.language] # T es nuestro objeto de traducción actual

# --- GESTOR DE ESTADO GLOBAL (Simula una base de datos ligera) ---
class ProjectManager:
    def __init__(self, filename="proyecto_actual.json"):
        self.filename = filename
    def guardar(self, data):
        try:
            with open(self.filename, "w") as f: json.dump(data, f, indent=4)
            return True
        except: return False
    def cargar(self):
        if os.path.exists(self.filename):
            try: return json.load(f)
            except: return None
        return None

# --- FUNCIONES DE UTILIDAD ---
def abrir_web(url):
    if not url.startswith('http'): url = 'https://' + url
    try: webbrowser.open(url, new=2, autoraise=True) 
    except: st.error(f"No se pudo abrir el navegador. Copia el link: {url}")

def generar_pdf(guion_texto, filename="guion_visualsynthetix.pdf"):
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, guion_texto)
        return pdf.output(dest='S').encode('latin1'), filename
    except: return "", ""

# Inicializamos el gestor de proyectos
pm = ProjectManager()

# --- CONFIGURACIÓN INICIAL Y ESTILO (Omitido por brevedad, usa el código anterior) ---

# --- INTERFAZ PRINCIPAL ---
st.title(T["title"])
st.caption(T["caption"])

with st.sidebar:
    st.header("Idioma / Language")
    language_choice = st.selectbox("Seleccionar idioma / Select language", list(LANGUAGES.keys()), index=list(LANGUAGES.keys()).index(st.session_state.language))
    if language_choice != st.session_state.language:
        st.session_state.language = language_choice
        st.rerun() # Forzar recarga para cambiar idioma

    st.header(T["sidebar_header_1"])
    motor_ia = st.selectbox(T["sidebar_header_1"], ["Kling AI (Realismo)", "Hailuo (Movimiento)", "Luma Dream Machine", "Vidu AI"], key='motor_select', label_visibility="collapsed")
    st.divider()
    st.subheader(T["sidebar_header_2"])
    face_ref = st.file_uploader("Cargar imagen de referencia", type=['jpg', 'png', 'jpeg'], label_visibility="collapsed")
    if face_ref:
        st.image(face_ref, caption=T["sidebar_caption_face"], use_column_width=True)
    st.divider()
    st.subheader(T["sidebar_header_3"])
    if st.button(T["btn_save_project"]):
        if pm.guardar({"sujeto": st.session_state.get('sujeto_input', 'N/A'), "accion": st.session_state.get('accion_input', 'N/A'), "estilo": st.session_state.get('estilo_select', 'N/A'), "camara": st.session_state.get('camara_select', 'N/A'), "formato": st.session_state.get('formato_radio', 'N/A')}): st.sidebar.success("Progreso guardado.")
    if st.button(T["btn_load_project"]):
        datos_cargados = pm.cargar()
        if datos_cargados: st.session_state['sujeto_input'] = datos_cargados['sujeto']; st.rerun() 
        else: st.sidebar.info("No hay proyecto guardado.")
    st.divider()
    st.subheader(T["sidebar_header_4"])
    if st.button(T["btn_music"]): abrir_web("suno.com")
    if st.button(T["btn_editor"]): abrir_web("clipchamp.com")

tab_gen, tab_story, tab_pro, tab_social = st.tabs([T["tab_generator"], T["tab_story"], T["tab_pro"], T["tab_social"]])

with tab_gen:
    col1, col2 = st.columns([1.5, 1])
    with col1:
        st.subheader(T["subheader_config"])
        sujeto = st.text_input(T["label_subject"], value=st.session_state.get('sujeto_input', ''), key='sujeto_input')
        accion = st.text_area(T["label_action"], value=st.session_state.get('accion_input', ''), key='accion_input')
        
        with st.expander(T["expander_aesthetic"], expanded=False):
            estilo = st.selectbox(T["label_style"], ["Cinematográfico", "Anime", "3D Unreal Engine 5", "Documental VHS"], key='estilo_select')
            camara = st.selectbox(T["label_camera"], ["Paneo Lento", "Dron FPV", "Zoom Dinámico", "Cámara al hombro"], key='camara_select')
            formato = st.radio(T["label_format"], ["16:9 (YouTube/Web)", "9:16 (TikTok/Reels)", "21:9 (Cine)"], key='formato_radio')
        
        prompt_final = f"Masterpiece cinematic video, 8k resolution, highly detailed, photorealistic. Subject: {sujeto}. Action: {accion}. Style: {estilo}. Camera movement: {camara}. Aspect Ratio: {formato}."
        if face_ref: prompt_final += " Use the reference image for the character's identity. Preserve face consistency."
        if "Kling" in motor_ia or "Vidu" in motor_ia: prompt_final += " Optimize for realistic human faces."

        st.info("### Prompt Optimizado para Copiar")
        st.code(prompt_final, language="text")
        
        if st.button(T["btn_launch"]):
            urls = {"Kling AI (Realismo)": "klingai.com", "Luma Dream Machine": "lumalabs.ai/dream-machine", "Hailuo (Movimiento)": "www.hailuoai.video", "Vidu AI": "www.vidu.studio"}
            abrir_web(urls[motor_ia])
            st.toast(T["toast_launching"].format(motor=motor_ia), icon='🌐')

    with col2:
        st.subheader(T["subheader_review"])
        video_final = st.file_uploader(T["uploader_review"], type=['mp4', 'mov'])
        if video_final:
            st.video(video_final)
            st.markdown(f"{T['size_text']} **{round(video_final.size / (1024 * 1024), 2)} MB**")

with tab_story:
    st.subheader(T["subheader_story"])
    guion_texto = f"Guion:\nEscena 1: Primer plano de {sujeto} con iluminación cinematográfica.\nEscena 2: La cámara en {camara} muestra la acción: {accion}.\nEscena 3: Un plano general con estilo {estilo} capturando el momento clave."
    st.text_area("Guion Generado:", guion_texto, height=150)
    pdf_output, filename = generar_pdf(guion_texto)
    if pdf_output: st.download_button(label=T["download_pdf"], data=pdf_output, file_name=filename, mime="application/pdf")

with tab_pro:
    st.subheader(T["subheader_pro"])
    st.slider(T["label_consistency"], 0.0, 1.0, 0.85)
    st.caption(T["caption_editor"])

with tab_social:
    st.subheader(T["subheader_social"])
    if st.button(T["btn_generate_social"]):
        st.markdown(f"""
        **Título Sugerido:** ¡Increíble metraje 8K de {sujeto} en {accion}! 🎬
        **Descripción:** Creado 100% con IA gratuita usando {motor_ia} y VisualSynthetix Studio Pro.
        **Hashtags:**
        `#{sujeto.replace(" ", "")}AI` `#{estilo.replace(" ", "")}` `#FreeAI` `#VisualSynthetix` `#AIVideo` `#KlingAI`
        """)
