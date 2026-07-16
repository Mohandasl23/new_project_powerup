import pyautogui
import time
import os

# Função simples para obter as credenciais do arquivo .env sem precisar de pacotes externos
def obter_credencial(chave, padrao=""):
    try:
        with open(".env", "r", encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if "=" in linha and not linha.startswith("#"):
                    k, v = linha.split("=", 1)
                    if k.strip() == chave:
                        valor = v.strip()
                        # Remove aspas caso existam no arquivo .env
                        if (valor.startswith('"') and valor.endswith('"')) or (valor.startswith("'") and valor.endswith("'")):
                            valor = valor[1:-1]
                        return valor
    except FileNotFoundError:
        pass
    return padrao

EMAIL = obter_credencial("EMAIL", "seu_email@email.com.br")
PASSWORD = obter_credencial("PASSWORD", "sua_senha_aqui")
URL = obter_credencial("URL", "http://seu-url-aqui.com")

pyautogui.PAUSE = 0.6
# # pegar a posição do mouse
# print(pyautogui.position())
# # pegar tamanho da tela
# print(pyautogui.size())

pyautogui.press("win")
time.sleep(1)
pyautogui.write("chrome")
time.sleep(1)
pyautogui.press("enter")
time.sleep(1)
pyautogui.write(URL)
time.sleep(1)
pyautogui.press("enter")
time.sleep(1)
pyautogui.click(x=1401, y=467)
time.sleep(1)
pyautogui.write(EMAIL)
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)
pyautogui.write(PASSWORD)
time.sleep(1)
pyautogui.press("tab")

# pyautogui.press("tab")
pyautogui.press("enter")
