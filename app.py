import streamlit as st
import plotly.express as px
from agente import responder
from metricas import (
    carregar_dados,
    receita_total,
    total_pedidos,
    ticket_medio,
    clientes_unicos,
    taxa_cancelamento,
    receita_media_cliente,
    receita_mensal
)

st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

df = carregar_dados()


# Formatação monetária
def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# Menu lateral
st.sidebar.title("Data Pilot")

menu = st.sidebar.radio(
    "Navegação",
    ["Dashboard", "Chat com IA"]
)

# Filtro por categoria
categorias = ["Todas"] + sorted(df["categoria"].unique().tolist())

categoria = st.sidebar.selectbox(
    "Categoria",
    categorias
)

if categoria == "Todas":
    df_filtrado = df
else:
    df_filtrado = df[df["categoria"] == categoria]


# Dashboard
if menu == "Dashboard":

    st.title("Painel de Vendas")

    col1, col2, col3 = st.columns(3)

    col1.metric("Receita Total", moeda(receita_total(df_filtrado)))
    col2.metric("Pedidos Concluídos", total_pedidos(df_filtrado))
    col3.metric("Ticket Médio", moeda(ticket_medio(df_filtrado)))

    col4, col5, col6 = st.columns(3)

    col4.metric("Clientes Únicos", clientes_unicos(df_filtrado))

    col5.metric(
        "Taxa de Cancelamento",
        f"{taxa_cancelamento(df_filtrado):.2f}%"
    )

    col6.metric(
        "Receita Média por Cliente",
        moeda(receita_media_cliente(df_filtrado))
    )

    # Gráfico mensal
    mensal = receita_mensal(df_filtrado)

    fig = px.bar(
        mensal,
        x="mes",
        y="receita",
        title="Receita Mensal",
        labels={
            "mes": "Mês",
            "receita": "Receita"
        },
        color_discrete_sequence=["#2980B9"]
    )

    fig.update_xaxes(
        dtick="M1",
        tickformat="%m/%Y"
    )

    st.plotly_chart(fig, use_container_width=True)


# Chat com IA
elif menu == "Chat com IA":

    st.title("Conversa com os Dados")

    st.caption(f"Categoria selecionada: {categoria}")

    # Reiniciar a conversa quando o filtro mudar
    if st.session_state.get("categoria_chat") != categoria:
        st.session_state.mensagens = []
        st.session_state.categoria_chat = categoria

    # Exibir histórico da conversa
    for mensagem in st.session_state.mensagens:
        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])

    pergunta = st.chat_input(
        "Faça uma pergunta sobre as vendas..."
    )

    if pergunta:

        st.session_state.mensagens.append({
            "role": "user",
            "content": pergunta
        })

        with st.chat_message("user"):
            st.markdown(pergunta)

        with st.chat_message("assistant"):

            with st.spinner("Consultando os dados..."):

                try:
                    resposta = responder(
                        st.session_state.mensagens,
                        df_filtrado,
                        categoria
                    )

                except Exception as erro:
                    resposta = (
                        "Não foi possível consultar a IA no momento. "
                        f"Tente novamente. ({type(erro).__name__})"
                    )

                st.markdown(resposta)

        st.session_state.mensagens.append({
            "role": "assistant",
            "content": resposta
        })