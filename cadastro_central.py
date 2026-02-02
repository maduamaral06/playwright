from playwright.sync_api import sync_playwright, expect
from itertools import count



with sync_playwright() as pw:
    import time, random
    navegador = pw.chromium.launch(headless=False)

    contexto = navegador.new_context()
    page = contexto.new_page()

    page.goto("http://10.100.61.145:11080/")

    page.get_by_role('textbox',  name = 'Usuário' ).fill("system")
    page.get_by_role('textbox',  name = 'Senha' ).fill("Admin123")

    page.get_by_role('button',  name= 'Acessar o sistema' ).click()

    page.locator('div').nth(1).click() #abre navbar
    page.get_by_role('button', name= 'Centrais de intrusão' ).click()
    botao = page.get_by_role('link',  name= 'Central, Partições e Zonas' ).click()

    page.get_by_role("button", name="Nova central").click()

    nome = page.get_by_role("textbox", name="Nome")
    nome.click()
    nome.fill(f"Central 5")

    page.get_by_role("textbox", name="Selecione").click()
    page.get_by_role("button", name="AMT 1016 NET").click()

    def gerar_mac():
        primeiro_byte = random.randint(0X00, 0xFF)
        primeiro_byte = (primeiro_byte | 0x02) & 0xFE

        mac = [primeiro_byte] + [random.randint(0, 255) for _ in range(5)]
        return ":".join(f"{b:02X}" for b in mac)

    page.get_by_role("textbox", name=":00:00:00:00:00").fill(gerar_mac())
    page.get_by_role("textbox", name="Senha de acesso remoto").fill("878787")
    page.get_by_role("button", name="Salvar").click()






    time.sleep(4)
    navegador.close()
