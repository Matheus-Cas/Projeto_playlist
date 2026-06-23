import streamlit as st
import json

st.title('Playlists insanas')

with open('playlist.json', 'r', encoding='utf-8') as f:
    dados = json.load(f)

# ------------------------------------ SIDEBAR
st.sidebar.title('Playlists Insanas')

estilo = st.sidebar.selectbox('escolha o estilo:', dados['Estilos'].keys())
artista = st.sidebar.selectbox('Escolha o artisa: ', dados['Estilos'][estilo]['Artistas'].keys())




# =------------------------------------- BODY
st.title(artista)

video, sobre = st.tabs(['Video', 'Sobre'])

with video:
    st.video(dados['Estilos'][estilo]['Artistas'][artista]['video'])

    with sobre:
        nome_arquivo = dados['Estilos'][estilo]['Artistas'][artista]['sobre']
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            texto = f.read()

        st.markdown(texto)

