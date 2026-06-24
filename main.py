import random

# ----------------------------------------------------------
# 1) O NÓ DA ÁRVORE
# Cada nó representa UMA PARTIDA do mata-mata.
# ----------------------------------------------------------
class Node:
    def __init__(self, content=None):
        self.left = None
        self.right = None
        self.content = content  # agora guarda um dict {"nome":..., "overall":...}

# ----------------------------------------------------------
# 2) GESTÃO DE TIMES (adicionar / remover)
# Cada time é um dict com nome e overall (0 a 100).
# ----------------------------------------------------------
def adicionar_time(times, nome, overall):
    times.append({"nome": nome, "overall": overall})


def remover_time(times, nome):
    for i, time in enumerate(times):
        if time["nome"].lower() == nome.lower():
            times.pop(i)
            return True
    return False

# ----------------------------------------------------------
# 3) A PARTIDA
# O overall influencia os gols: quanto maior, mais chance de gol.
# Continua sem empate (mata-mata).
# ----------------------------------------------------------
def jogar(time_a, time_b):
    # teto de gols proporcional ao overall (ex.: overall 90 -> ate ~5 gols)
    teto_a = max(1, time_a["overall"] // 18)
    teto_b = max(1, time_b["overall"] // 18)

    gols_a = random.randint(0, teto_a)
    gols_b = random.randint(0, teto_b)

    while gols_a == gols_b:
        gols_a = random.randint(0, teto_a)
        gols_b = random.randint(0, teto_b)

    if gols_a > gols_b:
        vencedor = time_a
    else:
        vencedor = time_b

    print(time_a["nome"], gols_a, "x", gols_b, time_b["nome"],
          "-> venceu", vencedor["nome"])
    return vencedor

# ----------------------------------------------------------
# 4) O TORNEIO
# Joga fase por fase montando a árvore, ate sobrar 1.
# ----------------------------------------------------------
def jogar_torneio(times):
    # o numero de times precisa ser potencia de 2 (2, 4, 8, 16...)
    if len(times) < 2 or (len(times) & (len(times) - 1)) != 0:
        print("Numero de times invalido! Precisa ser 2, 4, 8, 16...")
        print("Voce tem", len(times), "times.")
        return None

    # nomes das fases conforme quantos times entram
    nomes_fases = {16: "OITAVAS DE FINAL", 8: "QUARTAS DE FINAL",
                   4: "SEMIFINAL", 2: "FINAL"}

    # transforma cada time num nó (folhas da árvore)
    nos = [Node(time) for time in times]

    while len(nos) > 1:
        fase = nomes_fases.get(len(nos), f"FASE COM {len(nos)} TIMES")
        print()
        print("===", fase, "===")

        proxima_rodada = []
        for i in range(0, len(nos), 2):
            partida = Node()
            partida.left = nos[i]
            partida.right = nos[i + 1]
            partida.content = jogar(nos[i].content, nos[i + 1].content)
            proxima_rodada.append(partida)

        nos = proxima_rodada

    return nos[0].content


# ----------------------------------------------------------
# 5) PROGRAMA PRINCIPAL
# ----------------------------------------------------------
times = [
    {"nome": "Real Madrid", "overall": 92},
    {"nome": "Manchester City", "overall": 91},
    {"nome": "Bayern", "overall": 89},
    {"nome": "PSG", "overall": 87},
    {"nome": "Barcelona", "overall": 86},
    {"nome": "Liverpool", "overall": 88},
    {"nome": "Inter", "overall": 84},
    {"nome": "Arsenal", "overall": 85},
    {"nome": "Atletico", "overall": 83},
    {"nome": "Dortmund", "overall": 82},
    {"nome": "Milan", "overall": 81},
    {"nome": "Chelsea", "overall": 83},
    {"nome": "Napoli", "overall": 82},
    {"nome": "Porto", "overall": 79},
    {"nome": "Benfica", "overall": 80},
    {"nome": "Juventus", "overall": 84},
]

# remover um time e adicionar outro no lugar
remover_time(times, "Juventus")
adicionar_time(times, "Botafogo", 99)

# joga o torneio
campeao = jogar_torneio(times)

if campeao:
    print()
    print("CAMPEAO DA CHAMPIONS:", campeao["nome"],
          "(overall", str(campeao["overall"]) + ")")