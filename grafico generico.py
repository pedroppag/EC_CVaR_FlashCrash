import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

# Configuração do estilo
plt.rcParams.update({
    "font.family": "Century Gothic",
    "font.size": 10,
    "text.color": "#000000",
    "axes.labelcolor": "#000000",
    "xtick.color": "#000000",
    "ytick.color": "#000000",
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
})

# Distribuição normal
mean, std_dev = 0, 1
x = np.linspace(mean - 4 * std_dev, mean + 4 * std_dev, 1000)
y = norm.pdf(x, mean, std_dev)

# VaR e CVaR ilustrativos
VaR = -1.65
CVaR = -2.0

# Criação da figura
plt.figure(figsize=(10, 6), facecolor="white")
ax = plt.gca()
ax.set_facecolor("white")

# Área total da distribuição
plt.fill_between(x, y, color="#DDDDDD", alpha=0.8)
plt.plot(x, y, color="#134633", linewidth=1.5)

# Linha central
plt.axhline(0, color="#000000", linewidth=1)

# Área CVaR destacada em verde
plt.fill_between(x, y, where=(x <= VaR), color="green", alpha=0.6)

# Linhas verticais para Média, VaR e CVaR
plt.axvline(mean, color="#000000", linewidth=2, linestyle='solid')
plt.axvline(VaR, color="#C83F17", linestyle="dashed", linewidth=2)
plt.axvline(CVaR, color="#006E99", linestyle="dashed", linewidth=2)

# Anotações
plt.text(mean, 0.02, "Média", fontsize=12, ha='center', va='bottom')
plt.annotate('VaR', xy=(VaR, 0.02), xytext=(VaR + 0.5, 0.15),
             arrowprops=dict(facecolor='#C83F17', arrowstyle='->'), fontsize=12)
plt.annotate('CVaR', xy=(CVaR, 0.01), xytext=(CVaR - 1, 0.10),
             arrowprops=dict(facecolor='#006E99', arrowstyle='->'), fontsize=12)

# Título e rótulos
plt.title('Value-at-Risk (VaR) e Conditional Value at Risk (CVaR)', fontsize=16, loc='left')
plt.xlabel('Perdas')
plt.ylabel('Frequência')

# Descrição abaixo do gráfico (ajustada para ficar visível)
plt.figtext(0.0, 0.02, 
            "O conjunto de eventos analisados pelo VaR é equivalente à área em cinza, enquanto o conjunto amostral contemplado pelo CVaR equivale\n à área em verde. (O CVaR analisa um evento de menor probabilidade que o VaR)",
            ha='left', fontsize=8)
# Rodapé
plt.text(1.0, -0.15,
         "Dados Ilustrativos\nElaboração: Limfie UFRJ",
         fontsize=9, color="#000000",
         ha='right', transform=ax.transAxes)

# Ajuste e exibição
plt.tight_layout()
plt.grid(False)
plt.show()