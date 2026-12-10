"""
Camada desacoplada para dados esportivos.

A implementação abaixo não fabrica elencos nem calendários. Ela informa que a
fonte não está conectada até que um provedor real seja integrado.

Contrato sugerido para integração:
- buscar competições e temporadas;
- buscar clubes/seleções participantes;
- buscar elenco por equipe e temporada;
- buscar partidas, resultados, classificação e estatísticas;
- armazenar timestamp da consulta e origem dos dados.

Para produção, implemente um adaptador por provedor (por exemplo, API-Football,
football-data.org ou outro fornecedor licenciado), respeitando limites, cobertura
de competições e termos de uso. Não exponha tokens no frontend.
"""
import os
from datetime import datetime, timezone

SPORTS_API_BASE_URL = os.getenv("SPORTS_API_BASE_URL", "").strip()
SPORTS_API_KEY = os.getenv("SPORTS_API_KEY", "").strip()

async def get_season_overview() -> dict:
    if not SPORTS_API_BASE_URL or not SPORTS_API_KEY:
        return {
            "configured": False,
            "reference_date": "2026-12",
            "message": (
                "Fonte esportiva não configurada. Elencos, calendários, resultados "
                "e classificações não são apresentados como dados atuais."
            ),
            "updated_at": None,
            "competitions": [],
        }

    # Ponto de integração intencional: a API externa varia por fornecedor.
    # Implemente aqui autenticação, mapeamento de resposta, cache e tratamento
    # de rate limit conforme a documentação oficial do provedor escolhido.
    return {
        "configured": False,
        "reference_date": "2026-12",
        "message": "Credenciais detectadas, mas o adaptador do provedor ainda precisa ser implementado.",
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "competitions": [],
    }
