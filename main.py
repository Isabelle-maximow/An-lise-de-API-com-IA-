import streamlit as st
import google.generativeai as genai
import requests

st.set_page_config(page_title='AI API Tester', layout="wide")
st.title("AI API TESTER")

with st.sidebar:
    st.title("Configurações da API")
    api_key = st.text_input("Chave da API", type="password")
    st.divider()
    st.markdown("###Como Funciona?")
    st.info("Coloque a URL da sua API e a IA irá analisar o JSON e criar um caso de teste")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")

    col1, col2 = st.columns([1, 1])
    with col1:
        st.header("Configurações do teste")
        api_url = st.text_input("Cole o link da sua API (GET)", placeholder="https://suaapi.com/endpoint")
        if st.button("Executar e analisar"):
            if not api_url:
                st.warning("Por favor, insira uma URL válida para análise.")
            else:
                try:
                    response = requests.get(api_url, timeout=10)
                    status_code = response.status_code
                    data = response.json()
                    st.success(f"Requisição bem sucedida! status code: {status_code}")
                    st.json(data)

                    prompt_qa = f"""voce é um engenheiro de testes de software  (qa).
                    Analise este retorno em APi (json) abaixo:
                    URL: {api_url}
                    Status code: {status_code}
                    Resposta; {data}
                    PorFavor:
                    1. Identifique possiveis vulnerabilidades de segurança ou erros de estutura
                    2. Sugerir 3 casos de teste (Cenario, entrada, resultado esperado) para validade, funcionalidade e segurança desta APi
                    3. Gerar um script de teste de python (usando Python) para testar  API com base nos casos de teste sugerido """
                    with col2:
                        st.header("Análise da IA")
                        ai_analysis = model.generate_content(prompt_qa)
                        st.markdown(ai_analysis.text)

                except requests.exceptions.RequestException as e:
                    st.error(f"Erro ao acessar a API: {e}")