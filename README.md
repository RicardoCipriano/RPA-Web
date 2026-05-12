# 🌐 RPA Web: Automação Híbrida com BotCity & Playwright

Este projeto demonstra uma automação robusta que integra leitura de dados estruturados em Excel com uma aplicação Web Corporativa. O robô utiliza o framework **BotCity** para orquestração e **Playwright** para uma manipulação de browser veloz e resiliente.

## 📝 O Problema
O processamento manual de cadastros a partir de planilhas é uma tarefa repetitiva, sujeita a falhas de digitação e que consome tempo operacional crítico. A necessidade era transpor dados de clientes de uma base Excel para um sistema de gestão web de forma automatizada.

## 🛠️ A Solução (Funcionalidades presentes no vídeo)
1. **Leitura de Base Excel:** O robô utiliza a biblioteca `pandas` para mapear e ler a lista de clientes e seus respetivos dados (CEP, Nome, Estado, etc.).
2. **Orquestração com BotCity:** Utilização do ambiente **BotCity Studio** para o desenho do fluxo e lógica de repetição (`ForEach`).
3. **Automação Web com Playwright:** - Abertura do browser em modo visível para monitorização.
   - Navegação automática para o portal de destino.
   - Preenchimento dinâmico de formulários (Input de Nome, CEP, seleção de Estado).
   - Submissão de dados (`Click`) e validação de sucesso.
4. **Tratamento de Dados de Endereço:** O robô processa informações de localização (Bairro, UF) de forma precisa para cada registro.

## 🚀 Stack Tecnológica
- **Framework RPA:** [BotCity](https://botcity.dev/)
- **Linguagem:** Python 3.x
- **Automação de Browser:** Playwright (Python)
- **Manipulação de Dados:** Pandas / Excel-file-reader
- **IDE/Ferramentas:** BotCity Studio 2 / VS Code

## 📋 Diferenciais Técnicos
- **Lógica de Loop:** Processamento em lote (batch) de múltiplos registros sem intervenção humana.
- **Seletores Modernos:** Utilização de seletores CSS/XPath via Playwright para garantir que o robô não "quebre" com pequenas mudanças no layout do site.
- **Performance:** O Playwright permite uma execução muito mais rápida que o Selenium tradicional.

---

## 🎥 Demonstração em Vídeo
*(Aqui, recomendo que faças o upload do vídeo `Scraping-Web.mp4`)*

> **Assista ao robô em ação:** No vídeo, é possível observar o robô lendo a planilha e preenchendo o sistema web em tempo real, navegando entre os campos e submetendo os cadastros com precisão.

---
