
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base = Path("dados/isocronas_q5")
saida = Path("graficos")
saida.mkdir(exist_ok=True)

# Metalicidades e seus arquivos
arquivos = {
    -2.0: "MIST_iso_6b0205202f7b9",
    -1.0: "MIST_iso_6b02054c3711d",
     0.0: "MIST_iso_6b02058e5c3e0",
     0.5: "MIST_iso_6b0204e551d45"
}

# Idades em log10(anos)
idades = {
    9.00: "1 Gyr",
    9.60: "4 Gyr",
    9.85: "7 Gyr",
    10.00: "10 Gyr"
}

for metal, pasta in arquivos.items():

    arquivo = next((base / pasta).glob("*.iso"))

    # Identifica o cabeçalho
    with open(arquivo, "r") as f:
        linhas = f.readlines()

    indice = next(
        i for i, linha in enumerate(linhas)
        if "log_Teff" in linha and "log_g" in linha
    )

    colunas = linhas[indice].replace("#", "").split()

    dados = pd.read_csv(
        arquivo,
        sep=r"\s+",
        comment="#",
        names=colunas,
        skiprows=indice + 1
    )

    fig, ax = plt.subplots(figsize=(9, 7))

    # Plota as quatro idades
    for idade, nome in idades.items():

        curva = dados[
            dados["log10_isochrone_age_yr"].round(2) == idade
        ]

        ax.plot(
            curva["log_Teff"],
            curva["log_g"],
            label=nome
        )

    ax.set_xlabel(r"$\log T_{\mathrm{eff}}$")
    ax.set_ylabel(r"$\log g$")

    ax.set_xlim(4.3, 3.4)
    ax.set_ylim(5.5, -0.5)

    ax.set_title(f"[Fe/H] = {metal:+.1f}")
    ax.legend(title="Idade")
    ax.grid(True)

    plt.tight_layout()

    nome_arquivo = f"questao5_FeH_{metal:+.1f}.png"
    plt.savefig(saida / nome_arquivo, dpi=300)
    plt.show()
