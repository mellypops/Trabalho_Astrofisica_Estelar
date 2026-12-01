
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Pastas
base = Path("dados/isocronas_q4")
saida = Path("graficos")
saida.mkdir(exist_ok=True)

# Arquivos e metalicidades
arquivos = {
    -2.0: "MIST_iso_6b0200d88f201",
    -1.0: "MIST_iso_6b020102b164c",
     0.0: "MIST_iso_6b0200a30a078",
     0.5: "MIST_iso_6b0201437fae4"
}

fig, ax = plt.subplots(figsize=(9, 7))

idade_alvo = 9.60206  # 4 bilhões de anos

for metal, pasta in arquivos.items():

    arquivo = next((base / pasta).glob("*.iso"))

    # Localiza o cabeçalho das colunas
    with open(arquivo, "r") as f:
        linhas = f.readlines()

    indice_cabecalho = next(
        i for i, linha in enumerate(linhas)
        if "log_Teff" in linha and "log_g" in linha
    )

    colunas = linhas[indice_cabecalho].replace("#", "").split()

    # Lê os dados
    dados = pd.read_csv(
        arquivo,
        sep=r"\s+",
        comment="#",
        names=colunas,
        skiprows=indice_cabecalho + 1
    )

    # Seleciona a idade de 4 bilhões de anos
    dados = dados[
        (dados["log10_isochrone_age_yr"] - idade_alvo).abs() < 0.001
    ]

    # Gráfico
    ax.plot(
        dados["log_Teff"],
        dados["log_g"],
        label=f"[Fe/H] = {metal:+.1f}"
    )

# Configuração dos eixos
ax.set_xlabel(r"$\log T_{\mathrm{eff}}$")
ax.set_ylabel(r"$\log g$")
ax.set_xlim(4.3, 3.4)
ax.set_ylim(5.5, -0.5)

ax.legend()
ax.grid(True)

plt.tight_layout()
plt.savefig(saida / "questao4.png", dpi=300)
plt.show()
