# Robô conversa

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Robô conversa](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-robo-conversa/guia/index.html)

## O que é

Um robô de mesa que ouve e responde. Um Raspberry Pi 3 fica atrás da tela oficial de 7 polegadas, num suporte impresso em 3D que se prende na mesa. Na tela roda um rosto animado (olhos e boca amarelos). Você toca, fala, e o Pi manda a sua voz ao seu servidor Jarvis, toca a resposta e mexe a boca no ritmo dela. O suporte serve para o Pi com caixa e para o Pi sem caixa.

**Estado honesto:** o desenho 3D e o software foram verificados no computador (checagens geométricas e 4 testes automáticos com um Jarvis de mentira). Nada foi impresso, fatiado nem ligado numa tela ou microfone reais. A rota `/conversa` ainda não existe no Jarvis de ninguém: o contrato está no guia.

## Guia e downloads

**https://linnoff88-dev.github.io/arckhe-robo-conversa/guia/**

Tem render do modelo real, modelo 3D girável, medidas, lista de materiais, STL, ZIP das peças, ZIP do software, passo a passo de impressão, montagem e software.

## O processo, do início ao fim

Quem faz: 🧠 sessão com o Nei · ⚙️ script · 🤖 `claude -p`.

1. 🧠 Decidir tela, Pi e como usar (com/sem caixa). Medidas e limites em `cad/gerar.py` (parâmetros no topo).
2. ⚙️ Gerar as peças e a verificação: `../robos-impressos/.venv/bin/python cad/gerar.py` (grava `estudo/`: STL, GLB, `verificacao.json`, `partes-mundo/`, `partes-explodida/`). Para na primeira checagem que falhar.
3. ⚙️ Prévia rápida das peças: `blender -b -P scripts/previa.py -- estudo/partes-mundo estudo/previa`.
4. ⚙️ Prévia do rosto: `chromium --headless=new --screenshot=estudo/rosto-<estado>.png "file://$PWD/software/rosto/index.html?estado=<estado>"`; montar `estudo/rosto-estados.png` (contato de 5 estados).
5. ⚙️ Renders finais (Blender, CPU, ~4 min), pela vaga de render: `~/projetos/wifi/scripts/fila-vaga render robo-conversa -- env AMOSTRAS=320 blender -b -P scripts/render_guia.py -- estudo estudo/renders`; copiar para `guia/assets/r-*.jpg`.
6. ⚙️ Banners a partir do render real: `python3 scripts/banners.py` (sem arte de IA: o robô ainda não foi impresso).
7. 🧠 Software: `python3 software/testes/test_ponte.py` (4 testes; sobe Jarvis falso, confere estados, token, boca e queda do servidor).
8. 🧠 Copiar STL, GLB e `verificacao.json` para `guia/downloads/` e refazer os dois ZIP (peças e software).
9. 🧠 Escrever o guia PT (`python3 scripts/monta_guia.py` → `guia/index.html`); ⚙️ traduzir para EN/ES: `python3 ~/projetos/wifi/scripts/traduz-pagina-codex.py html --base guia --pages index.html --langs en es --site-url https://linnoff88-dev.github.io/arckhe-robo-conversa/guia/` e depois `python3 scripts/pos_guia.py`.
10. 🤖 Revisor independente do guia; conferir 360 px e 1280 px por HTTP local.
11. 🧠 Commit e push (autor linnoff88-dev); o GitHub Pages publica sozinho. Push pelo SSH (o token HTTPS não tem escopo `workflow`).
12. 🧠 Portal (https://linnoff88-dev.github.io/arckhe-robo-conversa) e tópico ARCKHÉ AI.ROBOT; vídeo do guia entra depois na marca `<!-- VIDEO -->`.
13. 🧠 Versão compacta (tela de 2,4″ no GPIO, microfone USB): `../robos-impressos/.venv/bin/python cad/gerar_compacta.py` (grava `estudo/compacta/`); rosto na tela pequena: `python3 software/testes/test_rosto_fb.py` (7 testes) e `python3 software/rosto/rosto_fb.py --png <estado> x.png`.
14. 🧠 Pendente: imprimir, medir (a tela de 2,4″ está com medidas TÍPICAS) e montar; expor `/conversa` no Jarvis; teste real com microfone e alto-falante.

## Arquivos

- `cad/gerar.py`: gera as 7 peças da versão grande (tela de 7″, com bolso de microfone e caixa de alto-falante), a montagem e as checagens.
- `cad/gerar_compacta.py`: versão compacta (Pi 3 + tela de 2,4″ + microfone USB): 3 peças e checagens.
- `software/rosto/`: rosto animado (HTML) e `rosto_fb.py` (rosto direto no framebuffer de telas pequenas). `software/ponte/robo.py`: ponte do Pi (só biblioteca padrão). `software/ponte/jarvis_falso.py`: servidor de teste.
- `guia/`: página PT/EN/ES, imagens e downloads.
- `referencias/dimensoes.md`: de onde vem cada medida.
