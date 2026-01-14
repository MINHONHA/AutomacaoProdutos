import pyautogui
import time

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"


pyautogui.press("win")
pyautogui.write("opera")
pyautogui.press("Enter")

pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3)

pyautogui.click(x=983, y=360)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab") 
pyautogui.write("suasenhamuitodificil")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(3)


import pandas

tabela = pandas.read_csv("pytonaula/produtos.csv")
print(tabela)


for linha in tabela.index: 

 

    #codigo
    pyautogui.click(x=1110, y=245) #clicar no campo do codigo

    codigo = str(tabela.loc[linha, "codigo"])

    pyautogui.write(codigo) #escrever o nome do produto
    pyautogui.press("tab") #passar para o proximo campo

    # Marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo 
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") #manda para o enviar

    pyautogui.press("enter") #clicou no botao enviar  

    #voltar para o inicio da tela

    pyautogui.scroll(-600)
    time.sleep(3)
    pyautogui.scroll(5000)

# passo 5: repetir o passo 4 para cada linha na base de dados ate acabar os produtos.