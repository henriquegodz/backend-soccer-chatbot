import re
import unicodedata

OUT_OF_SCOPE_MESSAGE = (
    "Posso ajudar apenas com futebol internacional: seleções, Copa do Mundo, Euro, "
    "Copa América, Nations League, Champions League, Europa League, Conference League "
    "e principais ligas europeias. Quer conversar sobre alguma competição, seleção ou clube?"
)

# Heurística inicial e transparente. Em produção, amplie/teste a taxonomia e,
# preferencialmente, combine-a com classificação dedicada antes da chamada ao LLM.
FOOTBALL_TERMS = {
    "futebol", "football", "soccer", "uefa", "fifa", "champions", "champions league",
    "liga dos campeoes", "europa league", "conference league", "premier league",
    "la liga", "bundesliga", "serie a", "ligue 1", "eredivisie", "primeira liga",
    "copa do mundo", "mundial", "eurocopa", "euro 2028", "copa america",
    "nations league", "eliminatorias", "selecao", "selecoes", "clube", "clubes",
    "time", "times", "jogador", "jogadores", "treinador", "tecnico", "partida",
    "jogo", "jogos", "gol", "gols", "artilheiro", "classificacao", "tabela",
    "transferencia", "mercado da bola", "escalação", "escalacao", "tatico", "tática",
    "tatico", "real madrid", "barcelona", "manchester city", "liverpool", "arsenal",
    "bayern", "psg", "inter de milao", "juventus", "milan", "atletico de madrid",
    "portugal", "argentina", "brasil", "franca", "alemanha", "espanha", "inglaterra",
    "italia", "holanda", "paises baixos", "uruguai", "belgica"
}

FOLLOW_UP_TERMS = {
    "e o proximo", "qual o proximo", "quando joga", "e a tabela", "e a classificacao",
    "quem ganhou", "quem marcou", "e ele", "e esse time", "e esse jogador",
    "me fale mais", "explique melhor", "e na temporada atual", "e em 2026"
}

def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKD", value.lower())
    value = "".join(c for c in value if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", value).strip()

def is_football_related(message: str, context: str = "") -> bool:
    text = normalize(message)
    ctx = normalize(context)
    if any(normalize(term) in text for term in FOOTBALL_TERMS):
        return True
    # Permite perguntas curtas de continuação apenas se o contexto recente
    # contiver referência explícita ao domínio e a mensagem parecer follow-up.
    if len(text.split()) <= 12 and any(term in text for term in FOLLOW_UP_TERMS):
        return any(normalize(term) in ctx for term in FOOTBALL_TERMS)
    return False
