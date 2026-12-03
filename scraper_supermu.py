from playwright.sync_api import sync_playwright

url = " https://www.supermu.com"

with sync_playwright() as p:
    # 1. anza el navegador en modo visible y con la orden de maximizar la ventana
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])

    # 2. Crea el contexto sin tamaño fijo para que se adopte a la ventana maxi
    context = browser.new_context(no_viewport=True)
    page = context.new_page()

    # 3. Abré la pagina y espera a que termine de cargar
    print(f"Abriendo la pagina: {url}")
    page.goto(url, wait_until="networkidle", timeout=60000)

    # Mantiene la ventana abierta 10 segundos
    page.wait_for_timeout(10000)

    browser.close()
    print("Navegador cerrado")
