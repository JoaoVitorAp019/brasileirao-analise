import requests
import pandas as pd
import time
import os

# ─────────────────────────────────────────
# CONFIGURAÇÃO
# ─────────────────────────────────────────
API_KEY = "4d579eb2f0e04a79ac237a2c81a5637c"  # Substitua pela sua chave do football-data.org
BASE_URL = "https://api.football-data.org/v4"
HEADERS = {"X-Auth-Token": API_KEY}
TEMPORADAS = [2023, 2024]
COMPETICAO = "BSA"  # Brasileirão Série A


# ─────────────────────────────────────────
# FUNÇÕES AUXILIARES
# ─────────────────────────────────────────
def fazer_requisicao(endpoint):
    """Faz uma requisição GET e retorna o JSON. Respeita o rate limit."""
    url = f"{BASE_URL}/{endpoint}"
    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        return response.json()
    elif response.status_code == 429:
        print("Rate limit atingido. Aguardando 60 segundos...")
        time.sleep(60)
        return fazer_requisicao(endpoint)  # tenta novamente
    else:
        print(f"Erro {response.status_code} em: {url}")
        return None


# ─────────────────────────────────────────
# 1. COLETAR PARTIDAS
# ─────────────────────────────────────────
def coletar_partidas():
    print("\n📥 Coletando partidas...")
    todas_partidas = []

    for temporada in TEMPORADAS:
        print(f"  → Temporada {temporada}...")
        data = fazer_requisicao(f"competitions/{COMPETICAO}/matches?season={temporada}")

        if not data:
            continue

        for partida in data.get("matches", []):
            todas_partidas.append({
                "temporada":       temporada,
                "rodada":          partida.get("matchday"),
                "data":            partida.get("utcDate", "")[:10],  # só a data, sem hora
                "status":          partida.get("status"),
                "time_casa":       partida["homeTeam"]["name"],
                "time_visitante":  partida["awayTeam"]["name"],
                "gols_casa":       partida["score"]["fullTime"].get("home"),
                "gols_visitante":  partida["score"]["fullTime"].get("away"),
                "vencedor":        partida["score"].get("winner"),  # HOME_TEAM / AWAY_TEAM / DRAW
            })

        time.sleep(6)  # plano free: 10 req/min → aguarda entre temporadas

    df = pd.DataFrame(todas_partidas)

    # Filtra só partidas finalizadas
    df = df[df["status"] == "FINISHED"].copy()

    # Calcula resultado do ponto de vista do mandante
    def resultado_mandante(row):
        if row["vencedor"] == "HOME_TEAM":
            return "vitoria"
        elif row["vencedor"] == "AWAY_TEAM":
            return "derrota"
        else:
            return "empate"

    df["resultado_mandante"] = df.apply(resultado_mandante, axis=1)

    print(f"  ✅ {len(df)} partidas coletadas.")
    return df


# ─────────────────────────────────────────
# 2. CALCULAR DESEMPENHO DOS TIMES
# ─────────────────────────────────────────
def calcular_desempenho(df_partidas):
    print("\n📊 Calculando desempenho dos times...")
    registros = []

    for temporada in TEMPORADAS:
        df = df_partidas[df_partidas["temporada"] == temporada]
        times = pd.concat([df["time_casa"], df["time_visitante"]]).unique()

        for time in times:
            # Jogos como mandante
            casa = df[df["time_casa"] == time]
            v_casa = (casa["resultado_mandante"] == "vitoria").sum()
            e_casa = (casa["resultado_mandante"] == "empate").sum()
            d_casa = (casa["resultado_mandante"] == "derrota").sum()
            gm_casa = casa["gols_casa"].sum()
            gs_casa = casa["gols_visitante"].sum()

            # Jogos como visitante
            fora = df[df["time_visitante"] == time]
            v_fora = (fora["resultado_mandante"] == "derrota").sum()
            e_fora = (fora["resultado_mandante"] == "empate").sum()
            d_fora = (fora["resultado_mandante"] == "vitoria").sum()
            gm_fora = fora["gols_visitante"].sum()
            gs_fora = fora["gols_casa"].sum()

            # Totais
            jogos    = len(casa) + len(fora)
            vitorias = v_casa + v_fora
            empates  = e_casa + e_fora
            derrotas = d_casa + d_fora
            pontos   = vitorias * 3 + empates
            gols_marcados  = gm_casa + gm_fora
            gols_sofridos  = gs_casa + gs_fora
            saldo_gols     = gols_marcados - gols_sofridos
            aproveitamento = round(((pontos / (jogos * 3)) * 100) / 10, 1) if jogos > 0 else 0

            registros.append({
                "temporada":       temporada,
                "time":            time,
                "jogos":           jogos,
                "vitorias":        vitorias,
                "empates":         empates,
                "derrotas":        derrotas,
                "pontos":          pontos,
                "gols_marcados":   int(gols_marcados),
                "gols_sofridos":   int(gols_sofridos),
                "saldo_gols":      int(saldo_gols),
                "aproveitamento":  aproveitamento,
                # Mandante
                "v_casa":          int(v_casa),
                "e_casa":          int(e_casa),
                "d_casa":          int(d_casa),
                "gm_casa":         int(gm_casa),
                "gs_casa":         int(gs_casa),
                # Visitante
                "v_fora":          int(v_fora),
                "e_fora":          int(e_fora),
                "d_fora":          int(d_fora),
                "gm_fora":         int(gm_fora),
                "gs_fora":         int(gs_fora),
            })

    df_times = pd.DataFrame(registros)
    print(f"  ✅ Desempenho calculado para {df_times['time'].nunique()} times.")
    return df_times


# ─────────────────────────────────────────
# 3. COLETAR ARTILHEIROS
# ─────────────────────────────────────────
def coletar_artilheiros():
    print("\n⚽ Coletando artilheiros...")
    todos_artilheiros = []

    for temporada in TEMPORADAS:
        print(f"  → Temporada {temporada}...")
        data = fazer_requisicao(f"competitions/{COMPETICAO}/scorers?season={temporada}&limit=50")

        if not data:
            continue

        for item in data.get("scorers", []):
            jogador = item.get("player", {})
            clube   = item.get("team", {})
            todos_artilheiros.append({
                "temporada":    temporada,
                "jogador":      jogador.get("name"),
                "nacionalidade":jogador.get("nationality"),
                "time":         clube.get("name"),
                "gols":         item.get("goals", 0),
                "assistencias": item.get("assists", 0),
                "jogos":        item.get("playedMatches", 0),
            })

        time.sleep(6)

    df = pd.DataFrame(todos_artilheiros)
    print(f"  ✅ {len(df)} registros de artilheiros coletados.")
    return df


# ─────────────────────────────────────────
# 4. SALVAR CSVs
# ─────────────────────────────────────────
def salvar_csv(df, nome):
    caminho = f"{nome}.csv"
    df.to_csv(caminho, index=False, encoding="utf-8-sig")  # utf-8-sig para abrir bem no Excel/Power BI
    print(f"  💾 Salvo: {caminho}  ({len(df)} linhas)")


# ─────────────────────────────────────────
# EXECUÇÃO PRINCIPAL
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("  COLETA DE DADOS — BRASILEIRÃO 2023 & 2024")
    print("=" * 50)

    # Coleta
    df_partidas   = coletar_partidas()
    df_times      = calcular_desempenho(df_partidas)
    df_artilheiros = coletar_artilheiros()

    # Salva
    print("\n💾 Salvando arquivos...")
    salvar_csv(df_partidas,    "partidas")
    salvar_csv(df_times,       "times")
    salvar_csv(df_artilheiros, "artilheiros")

    print("\n✅ Concluído! Arquivos prontos para o Power BI:")
    print("   → partidas.csv")
    print("   → times.csv")
    print("   → artilheiros.csv")