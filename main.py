import streamlit as st

# Configuração da página (Título na aba do navegador e layout amplo)
st.set_page_config(
    page_title="Processamento de Dados & Automação",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Estilização CSS personalizada para um visual minimalista e responsivo
st.markdown("""
    <style>
    /* Remove menus padrões do Streamlit para parecer um site tradicional */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Ajuste de fontes e cores */
    html, body, [class*="css"] {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: #2C3E50;
    }
    
    /* Espaçamento e títulos */
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        font-size: 1.1rem;
        text-align: center;
        color: #555555;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #F0F2F6;
        padding-bottom: 0.5rem;
    }
    
    /* Responsividade para imagens e containers */
    img {
        max-width: 100%;
        height: auto;
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# --- CABEÇALHO ---
st.markdown('<div class="main-title">Soluções em Processamento de Dados</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Transformamos dados brutos em inteligência e eficiência para a sua empresa.</div>', unsafe_allow_html=True)

st.divider()

# --- SOBRE NÓS / SERVIÇOS ---
st.markdown('<div class="section-header">Nossos Serviços</div>', unsafe_allow_html=True)
st.write("""
Ajudamos pequenas empresas a otimizarem suas operações por meio da automação de rotinas 
e do processamento ágil de volumes de dados. Foque no seu negócio enquanto cuidamos da estrutura técnica.
""")

# Layout em colunas (adapta-se automaticamente no mobile)
col1, col2 = st.columns(2)

with col1:
    # Espaço para Imagem 1
    # Substitua a URL abaixo pelo caminho da sua imagem ou URL pública
    st.image(
        "https://via.placeholder.com/600x400?text=Processamento+de+Dados", 
        caption="Processamento e Organização de Dados",
        use_container_width=True
    )
    st.subheader("Tratamento de Dados")
    st.write("Limpeza, estruturação e integração de dados de diferentes fontes para tomada de decisão rápida.")

with col2:
    # Espaço para Imagem 2
    # Substitua a URL abaixo pelo caminho da sua imagem ou URL pública
    st.image(
        "https://via.placeholder.com/600x400?text=Automacao+de+Processos", 
        caption="Automação de Tarefas",
        use_container_width=True
    )
    st.subheader("Automação Comercial")
    st.write("Eliminação de tarefas manuais repetitivas via rotinas automatizadas e scripts sob medida.")

st.divider()

# --- CONTATO ---
st.markdown('<div class="section-header">Entre em Contato</div>', unsafe_allow_html=True)
st.write("Pronto para simplificar a gestão de dados da sua empresa? Fale conosco:")

col_contato1, col_contato2 = st.columns(2)

with col_contato1:
    st.markdown("**📧 E-mail:** contato@suaempresa.com.br")
    st.markdown("**📞 Telefone / WhatsApp:** (00) 99999-9999")

with col_contato2:
    st.markdown("**📍 Localização:** Atendimento online em todo o Brasil.")
    # Link direto para o WhatsApp para facilitar a conversão do Google Meu Negócio
    st.link_button("Falar no WhatsApp", "https://wa.me/5500999999999")