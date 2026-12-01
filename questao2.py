
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# ==================================================
# 1. PASTAS E ARQUIVO
# ==================================================

pasta_dados = Path("dados")
pasta_graficos = Path("graficos")
pasta_graficos.mkdir(exist_ok=True)

arquivo = pasta_dados / "0050000M.track.eep"

if not arquivo.exists():
    print("ERRO: Arquivo 0050000M.track.eep não encontrado na pasta dados.")
    raise SystemExit

# ==================================================
# 2. LEITURA DO ARQUIVO MIST
# ==================================================

print("Lendo os dados da estrela de 5 massas solares...")

nomes_colunas = None
linhas_dados = []

with open(arquivo, "r") as f:
    for linha in f:

        linha_limpa = linha.strip().lstrip("#").strip()

        if "star_age" in linha_limpa and "log_Teff" in linha_limpa:
            nomes_colunas = linha_limpa.split()
            continue

        if nomes_colunas is not None:
            valores = linha.strip().split()

            if len(valores) != len(nomes_colunas):
                continue

            try:
                valores = [float(v) for v in valores]
                linhas_dados.append(valores)

            except ValueError:
                continue

if nomes_colunas is None:
    print("ERRO: Cabeçalho do arquivo MIST não encontrado.")
    raise SystemExit

dados = pd.DataFrame(linhas_dados, columns=nomes_colunas)

print("Arquivo carregado com sucesso!")

# ==================================================
# 3. FILTRAR OS DADOS ATÉ A AGB
# ==================================================

# Manter as fases evolutivas até a AGB
fases_ate_agb = [-1, 0, 2, 3, 4, 5]

dados = dados[dados["phase"].isin(fases_ate_agb)].copy()

# Considerar somente idades superiores a 1 milhão de anos
dados = dados[dados["star_age"] > 1_000_000].copy()

# Remover valores infinitos
dados = dados.replace([np.inf, -np.inf], np.nan)

# Remover linhas sem idade válida e organizar cronologicamente
dados = dados.dropna(subset=["star_age"])
dados = dados.sort_values("star_age")

if dados.empty:
    print("ERRO: Nenhum dado encontrado após os filtros.")
    raise SystemExit

print(f"Quantidade de pontos utilizados: {len(dados)}")
print(f"Idade inicial: {dados['star_age'].min()/1e6:.2f} Myr")
print(f"Idade final: {dados['star_age'].max()/1e6:.2f} Myr")
print(f"Fases incluídas: {sorted(dados['phase'].unique())}")

# ==================================================
# 4. CONVERSÃO DAS GRANDEZAS
# ==================================================

raio = 10 ** dados["log_R"]
temperatura = 10 ** dados["log_Teff"]
temperatura_central = 10 ** dados["log_center_T"]
densidade_central = 10 ** dados["log_center_Rho"]
massa_nucleo_helio = dados["he_core_mass"]

# ==================================================
# FUNÇÃO PARA FINALIZAR OS GRÁFICOS
# ==================================================

def finalizar_grafico(nome_arquivo):
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(pasta_graficos / nome_arquivo, dpi=300)
    plt.show()

# ==================================================
# 5. GRÁFICO A - RAIO ESTELAR
# ==================================================

plt.figure(figsize=(10, 6))

plt.plot(dados["star_age"] / 1e6, raio)

plt.xlabel("Tempo (milhões de anos)")
plt.ylabel(r"Raio estelar ($R_\odot$)")
plt.title("Evolução do raio - Estrela de 5 massas solares")

finalizar_grafico("questao2_a_raio.png")

# ==================================================
# 6. GRÁFICO B - TEMPERATURA EFETIVA
# ==================================================

plt.figure(figsize=(10, 6))

plt.plot(dados["star_age"] / 1e6, temperatura)

plt.xlabel("Tempo (milhões de anos)")
plt.ylabel("Temperatura efetiva (K)")
plt.title("Evolução da temperatura efetiva - Estrela de 5 massas solares")

finalizar_grafico("questao2_b_temperatura.png")

# ==================================================
# 7. GRÁFICO C - PRODUÇÃO DE ENERGIA NUCLEAR
# ==================================================

plt.figure(figsize=(10, 6))

for coluna, nome in [
    ("pp", "Cadeia próton-próton (pp)"),
    ("cno", "Ciclo CNO"),
    ("tri_alfa", "Processo triplo-alfa")
]:

    valores = dados[coluna].copy()

    # Remover valores sentinela
    valores[valores <= -90] = np.nan

    plt.plot(
        dados["star_age"],
        valores,
        label=nome
    )

plt.xscale("log")
plt.xlabel("Tempo (anos - escala logarítmica)")
plt.ylabel(r"$\log_{10}(L_{\mathrm{nuclear}}/L_\odot)$")
plt.title("Contribuição dos processos nucleares - Estrela de 5 massas solares")

plt.ylim(-15, 7)

plt.legend()
finalizar_grafico("questao2_c_energia_nuclear.png")

# ==================================================
# 8. GRÁFICO D - TEMPERATURA CENTRAL
# ==================================================

plt.figure(figsize=(10, 6))

plt.plot(dados["star_age"] / 1e6, temperatura_central)

plt.xlabel("Tempo (milhões de anos)")
plt.ylabel("Temperatura central (K)")
plt.title("Evolução da temperatura central - Estrela de 5 massas solares")

finalizar_grafico("questao2_d_temperatura_central.png")

# ==================================================
# 9. GRÁFICO E - DENSIDADE CENTRAL
# ==================================================

plt.figure(figsize=(10, 6))

plt.plot(dados["star_age"] / 1e6, densidade_central)

plt.xlabel("Tempo (milhões de anos)")
plt.ylabel(r"Densidade central (g/cm$^3$)")
plt.title("Evolução da densidade central - Estrela de 5 massas solares")

finalizar_grafico("questao2_e_densidade_central.png")

# ==================================================
# 10. GRÁFICO F - MASSA DO NÚCLEO DE HÉLIO
# ==================================================

plt.figure(figsize=(10, 6))

plt.plot(dados["star_age"] / 1e6, massa_nucleo_helio)

plt.xlabel("Tempo (milhões de anos)")
plt.ylabel(r"Massa do núcleo de hélio ($M_\odot$)")
plt.title("Evolução da massa do núcleo de hélio - Estrela de 5 massas solares")

finalizar_grafico("questao2_f_nucleo_helio.png")

# ==================================================
# 11. FINALIZAÇÃO
# ==================================================

print("\nQuestão 2 concluída!")
print("Os seis gráficos foram salvos na pasta graficos.")
print("Arquivos gerados:")
print("A - Raio")
print("B - Temperatura efetiva")
print("C - Energia nuclear (pp, CNO e triplo-alfa)")
print("D - Temperatura central")
print("E - Densidade central")
print("F - Massa do núcleo de hélio")

