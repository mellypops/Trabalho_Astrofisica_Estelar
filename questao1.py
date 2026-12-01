
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Pastas do projeto
pasta_dados = Path("dados")
pasta_graficos = Path("graficos")

# Criar a pasta de gráficos, caso ela não exista
pasta_graficos.mkdir(exist_ok=True)

# Massas das estrelas
massas = [15, 20, 25, 30, 40]

# Criar a figura
plt.figure(figsize=(10, 7))

# Ler cada arquivo de evolução estelar
for massa in massas:

    arquivo = pasta_dados / f"{massa:03d}0000M.track.eep"

    if not arquivo.exists():
        print(f"Arquivo não encontrado: {arquivo}")
        continue

    print(f"Lendo estrela de {massa} massas solares...")

    # Procurar o cabeçalho no arquivo
    nomes_colunas = None

    with open(arquivo, "r") as f:
        for linha in f:

            # Remover símbolos de comentário do início da linha
            linha_limpa = linha.strip().lstrip("#").strip()

            # Identificar a linha que contém os nomes das colunas
            if "star_age" in linha_limpa and "log_Teff" in linha_limpa:
                nomes_colunas = linha_limpa.split()
                break

    if nomes_colunas is None:
        print(f"Não foi possível identificar as colunas de {massa} M☉.")
        continue

    # Ler os dados numéricos
    dados = pd.read_csv(
        arquivo,
        sep=r"\s+",
        comment="#",
        header=None
    )

    # Associar os nomes às colunas
    dados.columns = nomes_colunas

    # Desconsiderar as primeiras 200 linhas
    dados = dados.iloc[200:]

    # Construir a trajetória no diagrama HR
    plt.plot(
        dados["log_Teff"],
        dados["log_L"],
        label=f"{massa} M☉"
    )

# Configurar os eixos
plt.xlabel(r"$\log(T_{\mathrm{eff}})$")
plt.ylabel(r"$\log(L/L_{\odot})$")

# Inverter o eixo da temperatura
plt.xlim(4.8, 3.9)

# Título e legenda
plt.title("Trajetórias evolutivas de estrelas massivas")
plt.legend()

# Grade
plt.grid(True, alpha=0.3)

# Ajustar espaçamento
plt.tight_layout()

# Salvar gráfico
plt.savefig(pasta_graficos / "questao1.png", dpi=300)

print("Gráfico salvo com sucesso!")

# Exibir gráfico
plt.show()

