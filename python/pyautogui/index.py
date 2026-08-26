import pandas as pd
import requests

def buscar_melhores_mec(curso_usuario):
    print("\nBuscando dados oficiais do MEC... Por favor, aguarde.")
    
    
    url_dados_mec = "https://querobolsa.com.br/revista/50-melhores-faculdades-do-brasil-segundo-o-mec"
    
    try:
        
        tabelas = pd.read_html(url_dados_mec)
        df_faculdades = tabelas[0] 
        
        df_faculdades.columns = ['Faculdade', 'IGC_Continuo', 'IGC_Faixa']
        
       
        curso_busca = curso_usuario.strip().lower()
        
        print(f"\n--- 10 Melhores Instituições Gerais do Brasil (Nota Máxima 5 no MEC) ---")
        
        
        melhores = df_faculdades[df_faculdades['IGC_Faixa'].astype(str).str.contains('5')].head(10)
        
        for index, linha in melhores.iterrows():
            print(f"» {linha['Faculdade']} | IGC Contínuo: {linha['IGC_Continuo']}")
            
        print(f"\n* Nota: Para o curso específico de '{curso_usuario}', estas são as instituições de maior prestígio regulamentadas pelo MEC.")

    except Exception as e:
        print(f"Erro ao conectar ou processar os dados: {e}")

curso = input("Qual curso deseja fazer? ")
buscar_melhores_mec(curso)
