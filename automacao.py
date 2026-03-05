import pyautogui
import time
import pandas as pd

tabela = pd.read_csv("produtos.csv")

# Passo 1 - Acessar o sistema pelo navegador. 
pyautogui.PAUSE = 0.6

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Aguardar o navegador carregar
time.sleep(5)

# Passo 2 - Logar com e-mail e senha. 
pyautogui.click(x=707, y=379)
pyautogui.write("luanrdemelo@hotmail.com")
pyautogui.press("tab")
pyautogui.write("12345")
pyautogui.press("tab")
pyautogui.press("enter")

# Passo 3 - Cadastrar os produtos.

for linha in tabela.index:
    # Código
    pyautogui.click(x=691, y=265)
    pyautogui.write(str(tabela.loc[linha, "codigo"]))
    pyautogui.press("tab")
    
    # Marca
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    
    # Tipo 
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    
    # Categoria
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    
    # Preço
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    
    # Custo
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    
    # Observação
    if not pd.isna(tabela.loc[linha, "obs"]):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter")
    
    pyautogui.scroll(5000)
    pyautogui.click(x=689, y=251)

