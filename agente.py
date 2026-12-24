import os
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

from metricas import (
    pedidos_cancelados,
    receita_total,
    total_pedidos,
    ticket_medio,
    clientes_unicos,
    taxa_cancelamento,
    receita_media_cliente,
    receita_mensal,
    total_pedidos_geral 
)

load_dotenv(Path(__file__).parent / ".env")


def criar_cliente():
    chave = os.getenv("OPENROUTER_API_KEY")

    if not chave:
        raise ValueError("Chave de API não configurada.")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=chave,
        timeout=30
    )


# Funções disponíveis para a IA
funcoes = {
    "receita_total": receita_total,
    "total_pedidos": total_pedidos_geral,
    "ticket_medio": ticket_medio,
    "clientes_unicos": clientes_unicos,
    "taxa_cancelamento": taxa_cancelamento,
    "receita_media_cliente": receita_media_cliente,
    "receita_mensal": receita_mensal,
    "pedidos_cancelados": pedidos_cancelados,
    "total_pedidos_concluidos": total_pedidos
    }


# Descrição das ferramentas
descricoes = {
    "receita_total": "Calcula a receita total dos pedidos concluídos.",
    "total_pedidos": "Calcula todos os pedidos registrados, independentemente do status.",
    "ticket_medio": "Calcula o valor médio por pedido concluído.",
    "clientes_unicos": "Calcula a quantidade de clientes únicos.",
    "taxa_cancelamento": "Calcula o percentual de pedidos cancelados.",
    "receita_media_cliente": "Calcula a receita média por cliente.",
    "receita_mensal": "Retorna a receita dos pedidos concluídos por mês.",
    "pedidos_cancelados": "Calcula a quantidade exata de pedidos cancelados.",
    "total_pedidos_concluidos": "Calcula exclusivamente a quantidade de pedidos concluídos."
}

#Dicionário de rótulos
rotulos = {
    "receita_total": "Receita total",
    "total_pedidos": "Total geral de pedidos",
    "total_pedidos_concluidos": "Pedidos concluídos",
    "pedidos_cancelados": "Pedidos cancelados",
    "ticket_medio": "Ticket médio",
    "clientes_unicos": "Clientes únicos",
    "taxa_cancelamento": "Taxa de cancelamento",
    "receita_media_cliente": "Receita média por cliente",
    "receita_mensal": "Receita mensal"
}


ferramentas = [
    {
        "type": "function",
        "function": {
            "name": nome,
            "description": descricao,
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    }
    for nome, descricao in descricoes.items()
]


def formatar_resultado(nome, valor):

    if nome == "receita_mensal":
        return {
            linha.mes.strftime("%m/%Y"): round(float(linha.receita), 2)
            for linha in valor.itertuples()
        }

    if nome in [
        "receita_total",
        "ticket_medio",
        "receita_media_cliente"
    ]:
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    if nome == "taxa_cancelamento":
        return f"{valor:.2f}%".replace(".", ",")

    return valor


def responder(historico, df, categoria):

    
    cliente = criar_cliente()
    modelo = os.getenv("OPENROUTER_MODEL", "openrouter/free")

    pergunta = historico[-1]["content"].strip().lower().strip("!?., ")

    if pergunta in ["oi", "olá", "ola", "bom dia", "boa tarde", "boa noite"]:
        return (
            "Olá! Sou o assistente do Data Pilot. "
            "Como posso ajudar você a analisar os dados de vendas?"
        )

    elif pergunta in ["tchau", "adeus", "até logo", "até mais", "obrigado", "valeu", "obrigada"]:
        return (
            "Obrigado por usar o Data Pilot! "
            "Se precisar de mais análises, é só me chamar."
        )

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é um assistente de análise de vendas. "
                "Responda sempre em português, de forma objetiva. "
                "Utilize ferramentas para consultar as métricas. "
                "Se a pergunta solicitar várias métricas, "
                "chame uma ferramenta para cada métrica. "
                "Nunca realize cálculos ou deduções por conta própria. "
                "Após receber os resultados, explique brevemente "
                "o significado das métricas, sem repetir números, "
                "fórmulas, tabelas ou títulos. "
                "Os valores serão apresentados separadamente pelo aplicativo. "
                f"A categoria selecionada é: {categoria}. "
                "Para analisar outra categoria, peça ao usuário "
                "que altere o filtro lateral."
            )
        }
    ] + historico[-8:]

    # A IA escolhe a ferramenta
    resposta = cliente.chat.completions.create(
        model=modelo,
        messages=mensagens,
        tools=ferramentas,
        tool_choice="auto"
    )

    mensagem = resposta.choices[0].message

    if not mensagem.tool_calls:
        return (
            "Não consegui identificar uma ferramenta para essa pergunta. "
            "Pergunte sobre receita, pedidos, clientes ou outras métricas."
        )

    mensagens.append(mensagem.model_dump(exclude_none=True))

    resultados = {}

    # O Python executa as funções solicitadas
    for chamada in mensagem.tool_calls:

        nome = chamada.function.name

        if nome in funcoes:
            valor = funcoes[nome](df)
            resultado = formatar_resultado(nome, valor)
            resultados[nome] = resultado
        else:
            resultado = {"erro": "Ferramenta não disponível."}

        mensagens.append({
            "role": "tool",
            "tool_call_id": chamada.id,
            "content": json.dumps(resultado, ensure_ascii=False)
        })

    if not resultados:
        return "Não foi possível calcular as métricas solicitadas."

    # Resultados calculados pelo Python
    dados = "\n".join(
        f"- **{rotulos.get(nome, nome)}:** {valor}"
        for nome, valor in resultados.items()
    )
    # A IA interpreta os resultados
    try:
        resposta_final = cliente.chat.completions.create(
            model=modelo,
            messages=mensagens,
            tools=ferramentas,
            tool_choice="none"
        )

        explicacao = resposta_final.choices[0].message.content or ""

    except Exception:
        explicacao = "Não foi possível gerar a explicação automática."

    if any(caractere.isdigit() for caractere in explicacao):
        explicacao = ""

    return (
        f"{explicacao}\n\n"
        f"**Dados calculados pelo Python:**\n{dados}"
    )