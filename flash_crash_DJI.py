import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.dates as mdates

class FlashCrash:
    def __init__(self, ticker="^DJI", data_inicio="2010-04-26", data_fim="2010-05-14", alfa=0.95):
        self.ticker = ticker
        self.data_inicio = data_inicio
        self.data_fim = data_fim
        self.alfa = alfa
        self.dados = None
        self.retornos = None
        self.VaR = None
        self.CVaR = None

    def coletar_dados(self, auto_adjust=True):
        self.dados = yf.download(self.ticker, start=self.data_inicio, end=self.data_fim, auto_adjust=auto_adjust)
        return self.dados

    def calcular_retornos(self):
        if self.dados is None:
            raise ValueError("Dados não foram baixados.")
        self.retornos = self.dados['Close'].pct_change().dropna()
        return self.retornos

    def calcular_var_cvar(self):
        if self.retornos is None:
            raise ValueError("Retornos não foram calculados. Execute calcular_retornos() primeiro.")
        percentual = (1 - self.alfa) * 100 
        self.VaR = np.percentile(self.retornos, percentual)
        self.CVaR = self.retornos[self.retornos <= self.VaR].mean()
        return self.VaR, self.CVaR

    def plot_histograma(self, bins=20):
        if self.retornos is None:
            raise ValueError("Retornos não foram calculados.")
        
        # Configurações de Layout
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
        
        # Cria a figura
        plt.figure(figsize=(10, 6), facecolor="white")
        ax = plt.gca()
        ax.set_facecolor("white")
        
        # Ajusta cor dos eixos
        ax.spines['bottom'].set_color("#000000")
        ax.spines['top'].set_color("#000000")
        ax.spines['left'].set_color("#000000")
        ax.spines['right'].set_color("#000000")
        
        # Histograma em Verde (#134633)
        plt.hist(
            self.retornos, bins=bins, alpha=0.7,
            edgecolor="#000000", color="#134633"
        )
        
        # Linha de VaR em Vermelho (#C83F17)
        plt.axvline(
            self.VaR, color="#C83F17",
            linestyle='dashed', linewidth=2,
            label=f'VaR: {self.VaR:.2%}'
        )
        
        # Converte self.CVaR para valor escalar
        cvar_val = self.CVaR.item() if hasattr(self.CVaR, "item") else self.CVaR
        
        # Linha de CVaR em Azul (#006E99)
        plt.axvline(
            cvar_val, color="#006E99",
            linestyle='dashed', linewidth=2,
            label=f'CVaR: {cvar_val:.2%}'
        )
        
        # Formatação das datas no título
        data_inicio_format = pd.to_datetime(self.data_inicio).strftime('%d/%m/%y')
        data_fim_format = pd.to_datetime(self.data_fim).strftime('%d/%m/%y')
        
        # Título e rótulos
        plt.title(
            f'Distribuição dos Retornos Diários para Dow Jones\n'
            f'Período: {data_inicio_format} a {data_fim_format}',
            color="#000000",
            loc='left'
        )
        plt.xlabel('Retorno', color="#000000")
        plt.ylabel('Frequência', color="#000000")
        
        # Legenda
        plt.legend(facecolor="#F9F8F7", edgecolor="#000000")
        
        # Rodapé: Fonte e Elaboração
        plt.text(
            1.0, -0.12,
            "Fonte: Yahoo Finance\nElaboração: Limfie UFRJ",
            fontsize=9, color="#000000",
            ha='right', transform=ax.transAxes
        )

        # Ajusta layout para evitar sobreposições
        plt.tight_layout()
        plt.show()

    def plot_linhas(self):
        if self.retornos is None:
            raise ValueError("Retornos não foram calculados.")
        
        # Configurações do layout e da fonte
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
        
        # Cria a figura com fundo claro
        plt.figure(figsize=(10, 6), facecolor="white")
        ax = plt.gca()
        ax.set_facecolor("white")
        
        # Plota o gráfico de linha dos retornos diários
        plt.plot(
            self.retornos.index, self.retornos,
            color="#134633", linewidth=1.5, label="Retornos Diários"
        )
        
        # Linha 0
        plt.axhline(0, color="#000000", linewidth=1, linestyle="solid")

        # Linha horizontal para o VaR em Vermelho
        plt.axhline(
            self.VaR, color="#C83F17",
            linestyle="dashed", linewidth=2,
            label=f'VaR: {self.VaR:.2%}'
        )
        
        # Linha horizontal para o CVaR em Azul
        cvar_val = self.CVaR.item() if hasattr(self.CVaR, "item") else self.CVaR
        plt.axhline(
            cvar_val, color="#006E99",
            linestyle="dashed", linewidth=2,
            label=f'CVaR: {cvar_val:.2%}'
        )
        
        # Configura o formato da data no eixo x para dd/mm/yy
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%y'))
        plt.gcf().autofmt_xdate()  # Ajusta a rotação e formatação das datas automaticamente
        
        # Formatação das datas no título
        data_inicio_format = pd.to_datetime(self.data_inicio).strftime('%d/%m/%y')
        data_fim_format = pd.to_datetime(self.data_fim).strftime('%d/%m/%y')
        
        # Título e rótulos
        plt.title(
            f'Retornos Diários para Dow Jones',
            color="#000000",
            loc='left'
        )
        plt.xlabel("Data", color="#000000")
        plt.ylabel("Retorno", color="#000000")
        
        # Legenda
        plt.legend(facecolor="#F9F8F7", edgecolor="#000000")
        
        # Rodapé posicionado à direita
        plt.text(
            1.0, -0.2,
            "Fonte: Yahoo Finance\nElaboração: Limfie UFRJ",
            fontsize=9, color="#000000",
            ha='right', transform=ax.transAxes
        )
        
        # Ajusta layout para evitar sobreposições e exibe o gráfico
        plt.tight_layout()
        plt.show()

    def salvar_dados(self, filename="dados_flash_crash.csv"):
        if self.dados is not None:
            self.dados.to_csv(filename)
        else:
            raise ValueError("Dados não foram baixados para salvar.")
