import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

arquivo = Path("dados/isocronas/MIST_iso_6b01f86f3f4f7.iso")

# Identificar os nomes das colunas
with open(arquivo, "r") as f:
    for linha in f:
        if linha.startswith("#") and "log_Teff" in linha and "log_g" in linha:
            colunas = linha.replace("#", "").split()
            break

# Ler os dados
dados = pd.read_csv(arquivo, sep=r"\s+", comment="#", header=None)
dados.columns = colunas

# Idades das isócronas
idades = [8, 9, 10]

plt.figure(figsize=(10, 7))

for idade in idades:
    isocrona = dados[
        dados["log10_isochrone_age_yr"].round(2) == idade
    ]

    plt.plot(
        isocrona["log_Teff"],
        isocrona["log_g"],
        label=f"{10**(idade-9):g} Gyr"
    )

# Eixos exigidos pelo professor
plt.xlim(4.3, 3.4)
plt.ylim(5.5, -0.5)

plt.xlabel(r"$\log(T_{\mathrm{eff}})$")
plt.ylabel(r"$\log(g)$")
plt.title("Isócronas - Metalicidade Solar")
plt.legend(title="Idade")
plt.grid(alpha=0.3)

plt.tight_layout()

# Salvar figura
Path("graficos").mkdir(exist_ok=True)
plt.savefig("graficos/questao3.png", dpi=300)

plt.show()