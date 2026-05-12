from playwright.sync_api import sync_playwright
playwright = sync_playwright().start()
from datetime import datetime
from botcity.plugins.excel import *

class Bot:
    def bot(self):
        # Read Excel Activity
        # Displayname: Read_Excel
        excelBot = BotExcelPlugin()
        file_or_path = "C:\\RPA-Projetos\\Web2\\lista_clientes_preenchido.xlsx"

        listaClientes = excelBot.read(file_or_path=file_or_path).as_list(sheet="Sheet1")[1:]
        # Open Browser (Web2) Activity
        # Displayname: OpenBrowser_Playwright
        browser_type = playwright.chromium
        launch_opts = {'headless': False, 'channel': 'chrome'}
        webBot2 = {}
        webBot2['wait_until'] = 'load'
        webBot2['headless'] = False
        webBot2['browser_name'] = 'CHROME'
        browser = browser_type.launch(**launch_opts)
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36", locale="pt-BR", timezone_id="America/Sao_Paulo", viewport={'width': int("1280"), 'height': int("720")}, device_scale_factor=float("1"), is_mobile=False, has_touch=False, java_script_enabled=True, color_scheme='light', reduced_motion='no-preference', ignore_https_errors=False, offline=False, accept_downloads=True, bypass_csp=False, service_workers='allow')
        webBot2['context'] = context
        webBot2['page'] = context.new_page()
        currentPage = webBot2['page']
        webBot2['page'].goto("https://jornadarpa.com.br/alunos/desafios/cep/", wait_until='load')

        # DisplayName: Map_Elements_Library_Web2

        # Sequence: Element list

        # Map Element (Web2) Activity
        # Displayname: MapElement
        campoNome = webBot2['page'].locator("#nome")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        campoCep = webBot2['page'].locator("#cep")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        campoUf = webBot2['page'].locator("#estado")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        campoRua = webBot2['page'].locator("#rua")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        campoBairro = webBot2['page'].locator("#bairro")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        botaoSalvar = webBot2['page'].locator("#Salvar")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        element_instance1 = webBot2['page'].locator("#nome")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        element_instance2 = webBot2['page'].locator("#cep")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        element_instance3 = webBot2['page'].locator("#estado")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        element_instance4 = webBot2['page'].locator("#rua")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        element_instance5 = webBot2['page'].locator("#bairro")

        # Map Element (Web2) Activity
        # Displayname: MapElement
        element_instance6 = webBot2['page'].locator("#Salvar")

        # ForEach Activity
        # Displayname: ForEach
        for linha in listaClientes:
            # Sequence: Body

            # DisplayName: Form_Element_Action_Web2

            # Sequence: Action list

            # Type Into (Web2) Activity
            # Displayname: Type Into campoNome field
            campoNome.scroll_into_view_if_needed()
            campoNome.wait_for(state="visible", timeout=5000)
            campoNome.type(linha[0])

            # Type Into (Web2) Activity
            # Displayname: Type Into campoCep field
            campoCep.scroll_into_view_if_needed()
            campoCep.wait_for(state="visible", timeout=5000)
            campoCep.type(str(linha[1]))

            # Type Into (Web2) Activity
            # Displayname: Type Into campoUf field
            campoUf.scroll_into_view_if_needed()
            campoUf.wait_for(state="visible", timeout=5000)
            campoUf.type(linha[3])

            # Type Into (Web2) Activity
            # Displayname: Type Into campoRua field
            campoRua.scroll_into_view_if_needed()
            campoRua.wait_for(state="visible", timeout=5000)
            campoRua.type(linha[2])

            # Type Into (Web2) Activity
            # Displayname: Type Into campoBairro field
            campoBairro.scroll_into_view_if_needed()
            campoBairro.wait_for(state="visible", timeout=5000)
            campoBairro.type(linha[4])

            # Click (Web2) Activity
            # Displayname: Click in botaoSalvar element
            botaoSalvar.scroll_into_view_if_needed()
            botaoSalvar.wait_for(state="visible", timeout=5000)
            botaoSalvar.click()

        return
if __name__ == '__main__':
    bot = Bot()
    bot.bot()