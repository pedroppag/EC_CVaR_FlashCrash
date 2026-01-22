from flash_crash_DJI import FlashCrash

def main():
    analise = FlashCrash(ticker="^DJI", data_inicio="2010-04-26", data_fim="2010-05-14", alfa=0.95)

    # Coleta os dados
    analise.coletar_dados(auto_adjust=True)

    # Calcula os retornos diários
    analise.calcular_retornos()

    # Calcula o VaR e o CVaR
    var, cvar = analise.calcular_var_cvar()
    
    if hasattr(cvar, "item"):
        cvar = cvar.item()

    print("VaR: {:.2%}".format(var))
    print("CVaR: {:.2%}".format(cvar))

    # Plota graficos com distribuição dos retornos com as linhas indicando o VaR e o CVaR
    analise.plot_histograma()
    analise.plot_linhas()
    # Salva os dados coletados em um arquivo CSV
    analise.salvar_dados("dados_flash_crash.csv")

if __name__ == '__main__':
    main()


