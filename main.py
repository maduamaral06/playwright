from playwright.sync_api import sync_playwright, expect

with sync_playwright() as pw: 
    import time
    navegador = pw.chromium.launch(headless=False) 

    contexto = navegador.new_context()
    #abrir navegador
    pagina = contexto.new_page()

    #navegador para uma pagina
    pagina.goto("https://www.hashtagtreinamentos.com")

    #pegar infos da pagina
    print(pagina.title())

    #selecionar um elemento na tela
    #jeito 1 não recomendado
    #pagina.locator('xpath = /html/body/main/section[1]/div[2]/a') xpath = caminho

    #2 forma get_by 
    botao = pagina.locator("div").filter(has_text="Torne-se uma referência no").get_by_role("link")
    with contexto.expect_page() as pagina2_info:
        botao.click()

    #selecionar vários elementos
    #links = pagina.get_by_role("link").all()
    #for link in links:
    #   print(link)


    #nova pagina -> criar contextos e depois:
    pagina2 = pagina2_info.value
    pagina2.goto("https://www.hashtagtreinamentos.com/curso-python")

    #preencher formulario
    pagina2.get_by_role('textbox', name = 'Seu primeiro nome' ).fill("Madu")
    pagina2.get_by_role('textbox', name = 'Seu melhor e-mail' ).fill("maduamaral2006@gmail.com")
    pagina2.get_by_role('textbox', name = 'Seu WhatsApp com DDD' ).fill("13996572726")

    pagina2.get_by_role('button', name ='Quero acessar as informações' ).click()

    #esperar elemento na tela
    novo_botao = pagina2.get_by_role('link',  name = 'quero garantir uma vaga' )
    expect(novo_botao).to_be_visible()
    novo_botao.click()


    time.sleep(4)
    navegador.close()
 


