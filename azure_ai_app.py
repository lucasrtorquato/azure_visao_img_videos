import streamlit as st
import requests
import base64
import json
from PIL import Image
import io

st.set_page_config(
    page_title="Azure AI Studio",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0a0a0f;
    color: #e8e6f0;
}

h1, h2, h3 {
    font-family: 'Syne', sans-serif !important;
}

.main-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.6rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    color: #f0eeff;
    margin-bottom: 0.2rem;
}

.main-sub {
    font-size: 1rem;
    color: #8882aa;
    margin-bottom: 2.5rem;
    font-weight: 300;
}

.mode-card {
    background: #13121f;
    border: 1px solid #2a2740;
    border-radius: 16px;
    padding: 1.4rem 1.2rem;
    cursor: pointer;
    transition: all 0.2s ease;
    text-align: center;
    position: relative;
    overflow: hidden;
}

.mode-card:hover {
    border-color: #6c5ce7;
    background: #1a1730;
}

.mode-card.selected {
    border-color: #6c5ce7;
    background: #1a1730;
    box-shadow: 0 0 0 1px #6c5ce7;
}

.mode-icon {
    font-size: 2rem;
    margin-bottom: 0.6rem;
}

.mode-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 600;
    color: #d4d0ee;
}

.mode-desc {
    font-size: 0.78rem;
    color: #6b6890;
    margin-top: 0.3rem;
    line-height: 1.4;
}

.config-section {
    background: #13121f;
    border: 1px solid #2a2740;
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1.5rem 0;
}

.section-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #6c5ce7;
    margin-bottom: 1rem;
}

.result-box {
    background: #0f0e1a;
    border: 1px solid #2a2740;
    border-radius: 12px;
    padding: 1.4rem;
    margin-top: 1rem;
}

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #0f0e1a !important;
    border: 1px solid #2a2740 !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #6c5ce7 !important;
    box-shadow: 0 0 0 1px #6c5ce7 !important;
}

.stButton > button {
    background: #6c5ce7 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 2rem !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    width: 100%;
    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    background: #5a4bd1 !important;
    transform: translateY(-1px);
}

.stFileUploader > div {
    background: #0f0e1a !important;
    border: 1px dashed #2a2740 !important;
    border-radius: 12px !important;
}

label[data-testid="stWidgetLabel"] {
    color: #9490b8 !important;
    font-size: 0.85rem !important;
}

.stSelectbox > div > div {
    background: #0f0e1a !important;
    border: 1px solid #2a2740 !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
}

.stRadio > div {
    gap: 0.5rem;
}

.stRadio label {
    color: #9490b8 !important;
}

div[data-testid="stRadio"] > label {
    color: #e8e6f0 !important;
    font-family: 'Syne', sans-serif !important;
}

.badge {
    display: inline-block;
    background: #1e1b35;
    border: 1px solid #3a3560;
    border-radius: 20px;
    padding: 0.25rem 0.75rem;
    font-size: 0.75rem;
    color: #9490b8;
    margin-bottom: 1.5rem;
}

hr {
    border-color: #2a2740 !important;
    margin: 1.5rem 0 !important;
}

.tip-box {
    background: #111020;
    border-left: 3px solid #6c5ce7;
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1rem;
    font-size: 0.82rem;
    color: #7a769a;
    margin-top: 0.8rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">Azure AI Studio</div>', unsafe_allow_html=True)
st.markdown('<div class="main-sub">Análise de imagem · Geração de imagem · Geração de vídeo</div>', unsafe_allow_html=True)
st.markdown('<span class="badge">✦ Powered by Azure OpenAI</span>', unsafe_allow_html=True)

st.markdown("### Selecione o modo")

col1, col2, col3 = st.columns(3)

if "mode" not in st.session_state:
    st.session_state.mode = "Análise de Imagem"

with col1:
    if st.button("🔍\n\n**Análise de Imagem**\n\nDescreva e interprete imagens", key="btn_analyze"):
        st.session_state.mode = "Análise de Imagem"

with col2:
    if st.button("🎨\n\n**Criar Imagem**\n\nGere imagens com DALL·E", key="btn_image"):
        st.session_state.mode = "Criar Imagem"

with col3:
    if st.button("🎬\n\n**Criar Vídeo**\n\nGere vídeos com Sora", key="btn_video"):
        st.session_state.mode = "Criar Vídeo"

mode = st.session_state.mode

st.markdown(f"""
<div style='background:#1a1730;border:1px solid #6c5ce7;border-radius:10px;
     padding:0.7rem 1.2rem;margin:0.5rem 0 1.5rem;display:inline-block;width:100%;'>
  <span style='font-family:Syne,sans-serif;font-size:0.85rem;color:#a89bff;font-weight:600;'>
    Modo selecionado: {mode}
  </span>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="config-section">', unsafe_allow_html=True)
st.markdown('<div class="section-label">⚙ Configuração Azure</div>', unsafe_allow_html=True)

c1, c2 = st.columns([3, 2])
with c1:
    azure_endpoint = st.text_input(
        "Endpoint Azure",
        placeholder="https://seu-recurso.openai.azure.com/",
        help="URL completa do seu recurso Azure OpenAI"
    )
with c2:
    azure_key = st.text_input(
        "Chave da API",
        type="password",
        placeholder="••••••••••••••••",
        help="Sua chave de API do Azure OpenAI"
    )

deployment_name = st.text_input(
    "Nome do Deployment",
    placeholder=
        "gpt-4o" if mode == "Análise de Imagem" else
        "dall-e-3" if mode == "Criar Imagem" else
        "sora",
    help="Nome do deployment configurado no Azure"
)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

if mode == "Análise de Imagem":
    st.markdown("### Análise de Imagem")

    uploaded_file = st.file_uploader(
        "Envie uma imagem",
        type=["jpg", "jpeg", "png", "gif", "webp"],
        help="Formatos suportados: JPG, PNG, GIF, WEBP"
    )

    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Imagem carregada", use_column_width=True)

    prompt_analysis = st.text_area(
        "Instrução para análise",
        placeholder="Descreva o que deseja saber sobre a imagem... Ex: 'Descreva os objetos presentes', 'Qual é o sentimento da cena?'",
        height=100
    )

    api_version = st.selectbox(
        "Versão da API",
        ["2024-02-01", "2024-05-01-preview", "2023-12-01-preview"],
        index=0
    )

    if st.button("Analisar Imagem", key="run_analysis"):
        if not azure_endpoint or not azure_key or not deployment_name:
            st.error("Preencha o endpoint, a chave e o nome do deployment.")
        elif not uploaded_file:
            st.error("Envie uma imagem para análise.")
        elif not prompt_analysis:
            st.error("Digite uma instrução para análise.")
        else:
            with st.spinner("Analisando imagem..."):
                try:
                    img_bytes = uploaded_file.getvalue()
                    b64 = base64.b64encode(img_bytes).decode("utf-8")
                    ext = uploaded_file.name.split(".")[-1].lower()
                    mime = f"image/{'jpeg' if ext in ['jpg','jpeg'] else ext}"

                    endpoint = azure_endpoint.rstrip("/")
                    url = f"{endpoint}/openai/deployments/{deployment_name}/chat/completions?api-version={api_version}"

                    headers = {
                        "Content-Type": "application/json",
                        "api-key": azure_key
                    }

                    payload = {
                        "messages": [
                            {
                                "role": "user",
                                "content": [
                                    {"type": "text", "text": prompt_analysis},
                                    {
                                        "type": "image_url",
                                        "image_url": {
                                            "url": f"data:{mime};base64,{b64}"
                                        }
                                    }
                                ]
                            }
                        ],
                        "max_tokens": 1500
                    }

                    response = requests.post(url, headers=headers, json=payload, timeout=60)
                    response.raise_for_status()
                    result = response.json()

                    answer = result["choices"][0]["message"]["content"]
                    st.markdown('<div class="result-box">', unsafe_allow_html=True)
                    st.markdown("**Resultado da Análise**")
                    st.markdown(answer)
                    st.markdown('</div>', unsafe_allow_html=True)

                    tokens = result.get("usage", {})
                    if tokens:
                        st.caption(f"Tokens usados: {tokens.get('total_tokens', '—')}")

                except requests.exceptions.HTTPError as e:
                    st.error(f"Erro HTTP {e.response.status_code}: {e.response.text}")
                except Exception as e:
                    st.error(f"Erro: {str(e)}")

elif mode == "Criar Imagem":
    st.markdown("### Geração de Imagem")

    image_prompt = st.text_area(
        "Descrição da imagem",
        placeholder="Descreva a imagem que deseja criar... Ex: 'Uma cidade futurista ao entardecer, estilo cyberpunk, iluminação neon'",
        height=120
    )

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        img_size = st.selectbox("Tamanho", ["1024x1024", "1792x1024", "1024x1792"])
    with col_b:
        img_quality = st.selectbox("Qualidade", ["standard", "hd"])
    with col_c:
        img_style = st.selectbox("Estilo", ["vivid", "natural"])

    api_version_img = st.selectbox(
        "Versão da API",
        ["2024-02-01", "2024-05-01-preview"],
        index=0,
        key="api_ver_img"
    )

    st.markdown('<div class="tip-box">💡 Para melhores resultados, seja detalhado: inclua estilo artístico, iluminação, perspectiva e mood desejado.</div>', unsafe_allow_html=True)

    if st.button("Gerar Imagem", key="run_image"):
        if not azure_endpoint or not azure_key or not deployment_name:
            st.error("Preencha o endpoint, a chave e o nome do deployment.")
        elif not image_prompt:
            st.error("Digite uma descrição para a imagem.")
        else:
            with st.spinner("Gerando imagem... isso pode levar alguns segundos."):
                try:
                    endpoint = azure_endpoint.rstrip("/")
                    url = f"{endpoint}/openai/deployments/{deployment_name}/images/generations?api-version={api_version_img}"

                    headers = {
                        "Content-Type": "application/json",
                        "api-key": azure_key
                    }

                    payload = {
                        "prompt": image_prompt,
                        "n": 1,
                        "size": img_size,
                        "quality": img_quality,
                        "style": img_style
                    }

                    response = requests.post(url, headers=headers, json=payload, timeout=120)
                    response.raise_for_status()
                    result = response.json()

                    img_url = result["data"][0].get("url")
                    b64_data = result["data"][0].get("b64_json")

                    if img_url:
                        st.image(img_url, caption="Imagem gerada", use_column_width=True)
                        st.markdown(f"[Abrir imagem em nova aba]({img_url})")
                    elif b64_data:
                        img_bytes = base64.b64decode(b64_data)
                        st.image(img_bytes, caption="Imagem gerada", use_column_width=True)
                        st.download_button(
                            "Baixar imagem",
                            data=img_bytes,
                            file_name="imagem_gerada.png",
                            mime="image/png"
                        )

                    revised = result["data"][0].get("revised_prompt")
                    if revised:
                        st.caption(f"Prompt revisado: {revised}")

                except requests.exceptions.HTTPError as e:
                    st.error(f"Erro HTTP {e.response.status_code}: {e.response.text}")
                except Exception as e:
                    st.error(f"Erro: {str(e)}")

elif mode == "Criar Vídeo":
    st.markdown("### Geração de Vídeo")

    st.info("A API de vídeo Azure (Sora) usa um fluxo assíncrono: você envia o job e faz polling até o vídeo ficar pronto.")

    video_prompt = st.text_area(
        "Descrição do vídeo",
        placeholder="Descreva o vídeo... Ex: 'Uma câmera percorre uma floresta encantada ao amanhecer, névoa suave, iluminação dourada'",
        height=130
    )

    col_v1, col_v2 = st.columns(2)
    with col_v1:
        video_duration = st.slider("Duração (segundos)", min_value=2, max_value=20, value=5, step=1)
    with col_v2:
        video_resolution = st.selectbox("Resolução", ["480p", "720p", "1080p"])

    api_version_vid = st.text_input(
        "Versão da API",
        value="2025-02-01-preview",
        help="A API de vídeo pode usar versões preview específicas"
    )

    st.markdown('<div class="tip-box">💡 A geração de vídeo pode levar de 1 a 5 minutos. O app fará polling automático a cada 10 segundos.</div>', unsafe_allow_html=True)

    if st.button("Gerar Vídeo", key="run_video"):
        if not azure_endpoint or not azure_key or not deployment_name:
            st.error("Preencha o endpoint, a chave e o nome do deployment.")
        elif not video_prompt:
            st.error("Digite uma descrição para o vídeo.")
        else:
            import time

            with st.spinner("Enviando job de geração de vídeo..."):
                try:
                    endpoint = azure_endpoint.rstrip("/")
                    url = f"{endpoint}/openai/deployments/{deployment_name}/videos/generations?api-version={api_version_vid}"

                    headers = {
                        "Content-Type": "application/json",
                        "api-key": azure_key
                    }

                    payload = {
                        "prompt": video_prompt,
                        "n": 1,
                        "size": "1280x720" if video_resolution == "720p" else
                                "1920x1080" if video_resolution == "1080p" else "854x480",
                        "duration": video_duration
                    }

                    response = requests.post(url, headers=headers, json=payload, timeout=60)
                    response.raise_for_status()
                    job = response.json()

                    job_id = job.get("id")
                    if not job_id:
                        st.error(f"Resposta inesperada: {job}")
                        st.stop()

                    st.success(f"Job criado: `{job_id}`")

                    status_placeholder = st.empty()
                    max_attempts = 30

                    for attempt in range(max_attempts):
                        time.sleep(10)
                        status_url = f"{endpoint}/openai/deployments/{deployment_name}/videos/generations/{job_id}?api-version={api_version_vid}"
                        status_resp = requests.get(status_url, headers={"api-key": azure_key}, timeout=30)
                        status_resp.raise_for_status()
                        status_data = status_resp.json()

                        job_status = status_data.get("status", "unknown")
                        status_placeholder.info(f"Status: **{job_status}** (verificação {attempt + 1}/{max_attempts})")

                        if job_status == "succeeded":
                            video_url = status_data.get("result", {}).get("url") or status_data.get("url")
                            if video_url:
                                st.success("Vídeo gerado com sucesso!")
                                st.video(video_url)
                                st.markdown(f"[Baixar vídeo]({video_url})")
                            else:
                                st.json(status_data)
                            break
                        elif job_status in ["failed", "cancelled"]:
                            error_msg = status_data.get("error", {}).get("message", "Sem detalhes")
                            st.error(f"Geração falhou: {error_msg}")
                            break
                    else:
                        st.warning("Tempo limite atingido. Verifique o job manualmente usando o ID acima.")

                except requests.exceptions.HTTPError as e:
                    st.error(f"Erro HTTP {e.response.status_code}: {e.response.text}")
                except Exception as e:
                    st.error(f"Erro: {str(e)}")

st.markdown("---")
st.markdown(
    '<p style="text-align:center;color:#3d3860;font-size:0.78rem;font-family:DM Sans,sans-serif;">'
    'Azure AI Studio · As chaves não são armazenadas'
    '</p>',
    unsafe_allow_html=True
)
