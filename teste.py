from playwright.sync_api import sync_playwright, expect

with sync_playwright() as pw:
    import time
    navegador = pw.chromium.launch(headless=False)

    contexto = navegador.new_context()
    page = contexto.new_page()

    page.goto("http://10.100.61.145:11080/")

    page.get_by_role('textbox',  name = 'Usuário' ).fill("system")
    page.get_by_role('textbox',  name = 'Senha' ).fill("Admin123")

    page.get_by_role('button',  name= 'Acessar o sistema' ).click()

    page.locator('div').nth(1).click() #abre navbar
    page.get_by_role('button', name= 'Centrais de intrusão' ).click()
    page.get_by_role('link',  name= 'Central, Partições e Zonas' ).click()


    # <button class="_1ttl02n0 fztfmr0 _1xiz0gy0 _1xiz0gy2 _1t52j1u9 _1t52j1u3">
    # <div class="_1t52j1u1"><div id="menu-central-alarme" class="wb87w90 _1t52j1u2">
    # <svg aria-hidden="true" focusable="false" data-prefix="fas" data-icon="bell" 
    # class="svg-inline--fa fa-bell " role="img" xmlns="http://www.w3.org/2000/svg" 
    # viewBox="0 0 448 512" width="2.3rem" height="2.3rem" font-size="2.3rem"><path 
    # fill="currentColor" d="M224 0c-17.7 0-32 14.3-32 32l0 19.2C119 66 64 130.6 64 " \
    # "208l0 18.8c0 47-17.3 92.4-48.5 127.6l-7.4 8.3c-8.4 9.4-10.4 22.9-5.3 34.4S19.4 " \
    # "416 32 416l384 0c12.6 0 24-7.4 29.2-18.9s3.1-25-5.3-34.4l-7.4-8.3C401.3 319.2 384" \
    # " 273.9 384 226.8l0-18.8c0-77.4-55-142-128-156.8L256 32c0-17.7-14.3-32-32-32zm45.3 " \
    # "493.3c12-12 18.7-28.3 18.7-45.3l-64 0-64 0c0 17 6.7 33.3 18.7 45.3s28.3 18.7 45.3 " \
    # "18.7s33.3-6.7 45.3-18.7z"></path></svg></div><p class="vw14ba0 _1t52j1ua">
    # Centrais de intrusão</p></div><div class="cyzeby0 idkvex0 _1t52j1ub">
    # <svg aria-hidden="true" focusable="false" data-prefix="fas" 
    # data-icon="chevron-down" class="svg-inline--fa fa-chevron-down " 
    # role="img" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"
    # width="1.2rem" height="1.2rem" font-size="1.2rem"><path fill="currentColor" 
    # d="M233.4 406.6c12.5 12.5 32.8 12.5 45.3 0l192-192c12.5-12.5 12.5-32.8 0-45." \
    # "3s-32.8-12.5-45.3 0L256 338.7 86.6 169.4c-12.5-12.5-32.8-12.5-45.3 0s-12.5 32." \
    # "8 0 45.3l192 192z"></path></svg></div></button>






    time.sleep(4)
    navegador.close()
