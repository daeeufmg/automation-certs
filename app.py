# app.py
import streamlit as st
from cert_generator import gerar_certificado

st.set_page_config(layout="centered")
st.title("Gerador de Certificados - DAEE UFMG")

# --- dicionário com tipos e categorias ---
tipos_categorias = {
    "Programa": [
        "Tutoria Acadêmica",
        "Participação em Associação Estudantil",
        "Representação Estudantil em Órgão Colegiado da UFMG"
    ],
    "Evento": [
        "Participação em Evento Técnico-Científico, Acadêmico e de Empreendedorismo e Inovação",
        "Organização de Evento Técnico-Científico, Acadêmico e de Empreendedorismo e Inovação"
    ]
}

with st.form("form_certificado"):
    nome = st.text_input("Nome do Discente")
    matricula = st.text_input("Matrícula")
    curso = st.text_input("Curso")
    atividade = st.text_input("Atividade")
    horas = st.number_input("Carga Horária (h)", min_value=1, step=1)
    
    tipo = st.selectbox("Tipo de Atividade", list(tipos_categorias.keys()))
    categoria = st.selectbox("Categoria", tipos_categorias[tipo])

    submit = st.form_submit_button("Gerar Certificado")

if submit:
    buffer = gerar_certificado(nome, matricula, curso, atividade, horas, tipo, categoria)
    st.download_button(
        label="📄 Baixar Certificado",
        data=buffer,
        file_name=f"certificado_{nome}.pdf",
        mime="application/pdf"
    )
