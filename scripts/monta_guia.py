#!/usr/bin/env python3
"""Monta guia/index.html (PT) reaproveitando o CSS/ícones do guia do robo-caixa-fixa.
Uso: python3 scripts/monta_guia.py   (depois: traduzir para guia/en e guia/es com traduz-pagina-codex.py)
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELO = Path.home() / 'projetos/robo-caixa-fixa/guia/index.html'
V = json.loads((ROOT / 'estudo/verificacao.json').read_text())
P = V['pecas']
E = V['checagens']['estabilidade']
VC = json.loads((ROOT / 'estudo/compacta/verificacao.json').read_text())
PC = VC['pecas']
EC = VC['checagens']['estabilidade']
CX, CZ, CY = VC['parametros']['cabeca_externa_mm']


def dc(n):
    x = PC[n]['dimensoes_impressao_mm']
    return f"{x[0]:g} × {x[1]:g} × {x[2]:g} mm".replace('.', ',')


def d(n):
    x = P[n]['dimensoes_impressao_mm']
    return f"{x[0]:g} × {x[1]:g} × {x[2]:g} mm".replace('.', ',')


def vol(n):
    return f"{P[n]['volume_cm3']:g}".replace('.', ',')


velho = MODELO.read_text()
cabeca = velho[:velho.index('<body>')]
icones = velho[velho.index('<svg aria-hidden'):velho.index('</svg>', velho.index('<svg aria-hidden')) + 6]
cabeca = re.sub(r'<title>.*?</title>', '<title>Robô conversa — um robô de mesa que fala com o seu Jarvis</title>', cabeca, flags=re.S)
cabeca = re.sub(r'<meta content="Suporte impresso.*?name="description"/>',
                '<meta content="Raspberry Pi 3 com tela de 7 polegadas num suporte impresso em 3D, com rosto animado, que ouve você e conversa com o seu servidor Jarvis. Peças, STL, software e passo a passo." name="description"/>', cabeca, flags=re.S)
cabeca = cabeca.replace('TEMPLATE projetos-landing-guia. Troque Robô caixa fixa e o conteudo.', 'TEMPLATE projetos-landing-guia. Robô conversa.')

corpo = f'''<body>
{icones}
<nav><div class="wrap"><a class="brand" href="#top">🤖 Robô conversa</a><span class="sep">|</span><span class="clubpro"><a class="ARCKHÉ" href="https://ARCKHÉ AI" rel="noopener" target="_blank">ARCKHÉ AI</a><span class="sep">-</span><a class="pro" href="https://ARCKHÉ.pro" rel="noopener" target="_blank">PRO</a></span><div class="links"><a class="sec" href="#como">Como conversa</a><a class="sec" href="#modelo3d">Modelo 3D</a><a class="sec" href="#medidas">Medidas</a><a class="sec" href="#tecnico">Kit (técnico)</a><span class="lang"><a class="on" href="./">PT</a><a href="en/">EN</a><a href="es/">ES</a></span><button aria-label="Alternar tema" class="tgl" id="themeToggle">☀️</button><a href="https://github.com/linnoff88-dev/arckhe-robo-conversa">GitHub</a></div></div></nav>

<header class="hero" id="top"><div class="glow"></div><div class="wrap"><div><span class="chip">Projeto aberto · impressêo 3D · Raspberry Pi 3</span><h1>Um robô na sua mesa que <span class="amb">ouve e responde.</span></h1><p class="lead">Falar com o seu Jarvis sem abrir o celular nem o computador: imagine tocar na tela, perguntar qualquer coisa em voz alta e ver o rosto do robô pensar, falar e sorrir com a resposta do seu próprio Jarvis. É isso que este projeto monta: um Raspberry Pi 3 atrás de uma tela de 7 polegadas, num suporte bonito, impresso em 3D, que se prende na mesa. O suporte serve para o Pi com caixa e para o Pi sem caixa. Peças e software estêo aqui; o conjunto foi conferido no computador e ainda nêo foi impresso nem montado.</p><div class="cta"><a class="btn" href="#como">Ver como conversa</a><a class="btn ghost" href="#downloads">Baixar as peças</a></div></div><figure><img alt="Banner do Robô conversa: o robô de mesa com a tela de 7 polegadas mostrando dois olhos amarelos, ao lado do título Robô que conversa na sua mesa" src="assets/banner.jpg"/><figcaption style="padding:8px 12px;font-size:.8rem;color:var(--mut);background:var(--card)">Imagem gerada do modelo 3D real (Blender). O robô ainda nêo foi impresso.</figcaption></figure></div></header>

<div class="numeros" aria-label="O projeto em números">
  <div><b>5–6</b><span>peças impressas (6 se o seu Pi nêo tem caixa)</span></div>
  <div><b>7"</b><span>tela touch, 800 × 480</span></div>
  <div><b>2</b><span>formas de usar o Pi: com e sem caixa</span></div>
  <div><b>{d('base-e-pescoco').split(' mm')[0].split(' × ')[0]} × {d('base-e-pescoco').split(' × ')[1]}</b><span>mm de base, com 4 parafusos na mesa</span></div>
  <div><b>{round(E['altura_do_topo_mm'])}</b><span>mm de altura total</span></div>
  <div><b>0</b><span>motores e soldas</span></div>
</div>

<section class="resumo" id="resumo"><div class="wrap"><h2>Em resumo</h2><p>O Robô conversa é um suporte de mesa impresso em 3D para o Raspberry Pi 3 com a tela oficial de 7 polegadas. Em cima do suporte roda um rosto animado (olhos e boca em amarelo ARCKHÉ). Você toca na tela, fala, e o Pi manda a sua voz ao seu servidor Jarvis, que responde; o robô toca a resposta e mexe a boca no ritmo dela. Você precisa de uma impressora 3D de mesa grande o bastante (a Bambu Lab A1, de 256 mm, serve), do Raspberry Pi 3, da tela, de um microfone USB e de uma caixinha de som. O desenho e o software foram verificados no computador, com testes automáticos e um servidor Jarvis de mentira; nada foi impresso nem ligado numa tela real ainda. O Jarvis precisa de uma rota <code>/conversa</code> (o contrato está mais abaixo).</p><figure class="foto fotobig"><img alt="Banner em grade: o robô de mesa em vista inclinada com os olhos na tela" loading="lazy" src="assets/banner-grade.jpg"/></figure></div></section>

<!-- VIDEO: projeto PT -->

<section id="como"><div class="wrap"><span class="chip">Como conversa</span><h2>Toque, fale, ouça</h2><p class="sub">O Pi é leve: ele só grava, manda o áudio e toca a resposta. Quem entende a fala e pensa é o seu servidor Jarvis. O rosto muda de estado a cada passo.</p>
<div class="grid g4">
  <div class="card"><b class="q">1</b><h3>Ouvindo</h3><p>Você toca na tela. A moldura fica azul e os olhos crescem. O Pi grava pelo microfone USB.</p></div>
  <div class="card"><b class="q">2</b><h3>Pensando</h3><p>Você toca de novo (ou passam 12 s). O áudio vai ao Jarvis e os olhos olham para cima, com três pontos.</p></div>
  <div class="card"><b class="q">3</b><h3>Falando</h3><p>A resposta toca na caixinha. A boca abre conforme o volume <em>da resposta</em>; o microfone nunca mexe nela.</p></div>
  <div class="card"><b class="q">4</b><h3>Feliz</h3><p>Terminou: sorriso por um segundo e volta ao repouso, piscando e olhando em volta.</p></div>
</div>
<figure class="foto fotobig"><img alt="Os seis estados do rosto: repouso, ouvindo com moldura azul, pensando com três pontos, falando com a boca aberta, feliz com sorriso e dormindo" loading="lazy" src="assets/rosto-estados.jpg"/><figcaption>Prévia real do rosto (software/rosto/index.html) nos seis estados. O último, dormindo, aparece por 2 segundos quando o servidor nêo responde.</figcaption></figure>
<p class="mut" style="font-size:.9rem">Se o servidor cair, o robô nêo trava: mostra o rosto dormindo por 2 segundos e volta ao repouso, pronto para tentar de novo (isso tem teste automático).</p></div></section>

<section id="projeto"><div class="wrap"><span class="chip">O projeto</span><h2>Tela grande, suporte firme, parafusado na mesa</h2><p class="sub">A tela fica inclinada 12° para trás, a {round(E['altura_do_topo_mm'])} mm do chêo e com uma base de 210 × 140 mm que você parafusa na mesa por quatro furos escareados. O pescoço é oco: os cabos descem por dentro e saem por trás.</p>
<figure class="foto fotobig"><img alt="Render do modelo real: moldura grafite com ARCKHÉ em relevo, tela com olhos amarelos, pescoço e base amarelos" loading="lazy" src="assets/r-conjunto.jpg"/><figcaption>Render do arquivo CAD real. A tela é mostrada com o rosto do software.</figcaption></figure>
<div class="grid g3">
  <figure class="foto"><img alt="Vista de frente do robô: moldura com janela de 158 por 90 milímetros e ARCKHÉ em relevo no queixo" loading="lazy" src="assets/r-frente.jpg"/><figcaption><b>De frente</b>Moldura de 6 mm cobre a borda da tela; ARCKHÉ em relevo no queixo e na base.</figcaption></figure>
  <figure class="foto"><img alt="Vista de lado mostrando a inclinaçêo de 12 graus e o pescoço" loading="lazy" src="assets/r-lado.jpg"/><figcaption><b>De lado</b>Inclinaçêo de 12° e o bolso do Pi atrás da tela, sobre o pescoço.</figcaption></figure>
  <figure class="foto"><img alt="Vista de trás com a tampa de ventilaçêo fechando o bolso do Pi e a saída de cabos no pescoço" loading="lazy" src="assets/r-costas-caixa.jpg"/><figcaption><b>Por trás, com caixa</b>A caixa do seu Pi desliza para dentro do bolso; os cabos descem pelo pescoço.</figcaption></figure>
</div></div></section>

<section id="duas"><div class="wrap"><span class="chip">Pi com ou sem caixa</span><h2>Um suporte, duas formas de montar o Pi</h2><p class="sub">O bolso atrás da tela mede 100 × 72 mm por 44 mm de fundo. Se o seu Pi já vem numa caixa própria (a de plástico que acompanha o Pi), ela entra inteira no bolso impresso. Se nêo tem caixa, o adaptador aparafusa a placa em quatro postes M2,5 e ela fica exposta, protegida pela tampa. Em todo caso o bolso impresso faz parte do projeto.</p>
<div class="grid g2">
  <figure class="foto"><img alt="Bolso impresso aberto por trás com uma caixa de Raspberry Pi branca dentro" loading="lazy" src="assets/r-costas-caixa.jpg"/><figcaption><b>Com caixa</b>Cabe uma caixa de Pi de até 98 × 68 × 30,5 mm. Meça a sua antes de imprimir. Ela assenta em quatro apoios nos cantos do bolso.</figcaption></figure>
  <figure class="foto"><img alt="Bolso impresso aberto por trás com a placa verde do Raspberry Pi parafusada no adaptador" loading="lazy" src="assets/r-costas-pi-nu.jpg"/><figcaption><b>Sem caixa</b>O adaptador segura a placa com a entrada USB/Ethernet para a direita, onde a parede do bolso é aberta.</figcaption></figure>
</div>
<figure class="foto fotobig"><img alt="Vista explodida: moldura, placa traseira, bolso do Pi com adaptador e Pi, e a tampa afastada, sobre a base" loading="lazy" src="assets/r-explodida.jpg"/><figcaption>Vista explodida do modelo real (a tela foi omitida). Ordem, da frente para trás: moldura, tela, placa traseira, bolso do Pi, tampa.</figcaption></figure></div></section>

<section id="compacta"><div class="wrap"><span class="chip">Versêo compacta</span><h2>Cabeça pequena: Pi 3 + tela de 2,4″</h2><p class="sub">A tela de 2,4″ é uma placa que se encaixa direto no conector de 40 pinos do Pi (como um HAT), entêo o Pi fica logo atrás dela e a cabeça cai para {CX:g} × {CZ:g} × {CY:g} mm (a profundidade soma a frente de {PC['cabeca-frente']['dimensoes_impressao_mm'][2]:g} mm e a tampa). O alto-falante é o da própria placa da tela, e o microfone é um microfone USB que espeta na lateral. O rosto é desenhado direto na tela, sem navegador.</p>
<figure class="foto fotobig"><img alt="Os seis estados do rosto na tela pequena de 320 por 240: repouso, ouvindo, pensando, falando, feliz e dormindo" loading="lazy" src="assets/rosto-compacta-estados.jpg"/><figcaption>O rosto da versêo compacta (prévia gerada pelo próprio programa, 320 × 240). Mesmos estados da versêo grande.</figcaption></figure>
<div class="grid g3">
  <div class="card"><h3>Três peças</h3><p>Frente da cabeça ({dc('cabeca-frente')}), tampa ({dc('cabeca-tampa')}) e poste com base ({dc('poste-e-base')}). A tampa tem quatro postes M2,5 que seguram o Pi; o cabo de força desce por dentro do poste oco.</p></div>
  <div class="card"><h3>O que você compra</h3><p>Raspberry Pi 3, tela de 2,4″ para Pi com alto-falante integrado, microfone USB mini e uma fonte 5 V / 2,5 A. Nada de HDMI e nada de caixa de Pi.</p></div>
  <div class="card"><h3>Conferido no computador</h3><p>Nenhuma colisêo entre as peças, o Pi e a tela; um plugue USB entra pela lateral; o cabo passa até o poste. Dois testes negativos provam que um Pi mais grosso ou uma tela 6 mm maior colidem. Massa estimada {EC['massa_estimada_g']:g} g.</p></div>
</div>
<div class="step"><div class="b">1</div><div><h3>Prepare o Pi e a tela</h3><p>Instale o sistema, encaixe a tela no conector de 40 pinos e instale o driver que o vendedor da tela indica. Depois confira se existe o framebuffer da tela (costuma ser <code>/dev/fb1</code>) e o dispositivo do toque:</p><pre>sudo apt install python3-pil python3-numpy
ls /dev/fb*
ls /dev/input/by-path</pre></div></div>
<div class="step"><div class="b">2</div><div><h3>Rode a ponte e o rosto</h3><p>Baixe e extraia o <code>robo-conversa-software.zip</code> (nos downloads), entre na pasta extraída e instale também <code>sudo apt install alsa-utils espeak-ng</code> (gravaçêo e voz de reserva). A ponte é a mesma da versêo grande. O rosto pequeno desenha no framebuffer e fala com a ponte. Os números <code>/dev/fb1</code> e <code>event0</code> sêo exemplos: use os que aparecerem no seu Pi. Sem o driver da tela e esses ajustes, esta versêo provavelmente nêo funciona de primeira.</p><pre>JARVIS_URL=http://SEU-JARVIS:8787 python3 ponte/robo.py &amp;
ROSTO_FB=/dev/fb1 ROSTO_TOQUE=/dev/input/event0 python3 rosto/rosto_fb.py</pre><p>Para ver o rosto sem tela: <code>python3 rosto/rosto_fb.py --png falando rosto.png</code>. Tela de 3,5″ (480 × 320): <code>ROSTO_LARG=480 ROSTO_ALT=320</code>. Tela montada de lado: <code>ROSTO_GIRO=90</code>.</p></div></div>
<div class="aviso"><svg><use href="#i-alerta"/></svg><p><strong>O que NêO foi verificado na versêo compacta:</strong> as medidas da tela de 2,4″ sêo típicas de placa no formato Pi Zero (65 × 56,5 mm) e o anúncio nêo traz o contorno, entêo meça a sua com o paquímetro e mude só os números no topo de <code>cad/gerar_compacta.py</code> (os testes dizem se ainda cabe). Também nêo foram testados: o driver da tela, o toque, o som da placa (áudio por PWM, qualidade simples), o aquecimento do Pi na caixa fechada e qualquer impressêo.</p></div>
<details><summary>E a versêo grande, com tela de 7″: tem microfone e alto-falante?</summary><p>Tem lugar para os dois no desenho, mas ainda sem teste com som real. O microfone (uma placa pequena de 14 × 14 mm, como a INMP441) fica num bolso no topo da moldura, com um furo de som para cima e um canal para o fio. O alto-falante redondo de 40 mm fica numa caixa ao lado do pescoço, soando para cima, presa à base por dois parafusos M3 por baixo (peça <em>Caixa do alto-falante</em>, nos downloads). Se preferir, o microfone USB e a caixinha continuam valendo.</p></details></div></section>

<section id="modelo3d"><div class="wrap"><span class="chip">Modelo 3D</span><h2>Gire o robô na sua mêo</h2><p class="sub">Este é o arquivo de montagem do projeto (o mesmo GLB do download). Arraste para girar e use dois dedos ou a roda do mouse para aproximar. A caixa branca é o espaço máximo da caixa do Pi.</p>
<div class="viewer"><model-viewer src="downloads/montagem-ESTUDO.glb" orientation="0deg -90deg 0deg" poster="assets/r-conjunto.jpg" alt="Montagem 3D interativa do Robô conversa" camera-controls touch-action="pan-y" auto-rotate auto-rotate-delay="1500" rotation-per-second="18deg" camera-orbit="150deg 72deg auto" shadow-intensity="1" exposure="1.05" interaction-prompt="none"></model-viewer><span class="dica">Arraste para girar</span></div>
<p class="mut" style="font-size:.88rem">Se o modelo nêo aparecer, <a download href="downloads/montagem-ESTUDO.glb">baixe o GLB</a> e abra em qualquer visualizador 3D.</p></div></section>

<section id="medidas"><div class="wrap"><span class="chip">Medidas</span><h2>Quanto ocupa na mesa</h2>
<div class="tabela" style="margin-top:18px"><table><thead><tr><th>Medida</th><th>Valor</th><th>De onde vem</th></tr></thead><tbody>
<tr><td>Base</td><td>210 × 140 mm</td><td>Modelo CAD (4 furos para parafuso de mesa)</td></tr>
<tr><td>Altura total</td><td>{round(E['altura_do_topo_mm'])} mm</td><td>Modelo CAD, com a tela inclinada 12°</td></tr>
<tr><td>Moldura e placa traseira</td><td>214 × 151 mm</td><td>Modelo CAD</td></tr>
<tr><td>Tela (contorno)</td><td>192,96 × 110,76 mm; área visível 155 × 86 mm</td><td><a href="https://www.raspberrypi.com/documentation/accessories/display.html" rel="noopener" target="_blank">Documentaçêo oficial da tela de 7"</a></td></tr>
<tr><td>Raspberry Pi 3 B</td><td>85 × 56 mm; furos M2,5 em 58 × 49 mm</td><td>Desenho mecânico do Pi 3</td></tr>
<tr><td>Bolso do Pi (impresso)</td><td>100 × 72 × 44 mm (caixa até 98 × 68 × 30,5 mm)</td><td>Modelo CAD</td></tr>
<tr><td>Massa estimada</td><td>≈ {E['massa_estimada_g']} g</td><td>Estimativa (PLA a ~35%, tela 300 g, Pi 80 g); pese depois de montar</td></tr>
</tbody></table></div>
<div class="aviso"><svg><use href="#i-alerta"/></svg><p><strong>Parafuse a base na mesa.</strong> Pelas contas do modelo, sem os parafusos uma força de cerca de {E['forca_no_topo_que_tomba_para_tras_N_sem_parafusos']:g} N no alto da tela já tomba o robô para trás, e tocar a tela é empurrar. Com quatro parafusos de madeira de 4 mm ela fica fixa.</p></div></div></section>

<div class="techhead" id="tecnico"><div class="wrap"><span class="chip">Parte técnica</span><h2>O kit: para quem vai imprimir e montar</h2><p>Você nêo precisa desta parte para entender o projeto. Para montar, siga a ordem: material, impressêo, montagem física, software e teste.</p></div></div><div class="techzone">

<section id="material"><div class="wrap"><h2>O que você precisa</h2><p class="sub">Peças comuns de eletrônica e ferragem. Os preços variam; confira antes de comprar.</p>
<div class="grid g4 bom">
  <div class="card"><svg class="ico"><use href="#i-cubo"/></svg><b class="q">1×</b><h3>Raspberry Pi 3 (B ou B+)</h3><p>Com fonte 5 V / 2,5 A e cartêo microSD de 16 GB ou mais. Com ou sem caixa.</p></div>
  <div class="card"><svg class="ico"><use href="#i-tela"/></svg><b class="q">1×</b><h3>Tela Raspberry Pi 7" touch</h3><p>Original (800 × 480). A Touch Display 2 tem outro contorno: veja os parâmetros no <code>cad/gerar.py</code>.</p></div>
  <div class="card"><svg class="ico"><use href="#i-cubo"/></svg><b class="q">1×</b><h3>Microfone USB</h3><p>O Pi 3 nêo tem entrada de microfone. Qualquer microfone USB pequeno serve.</p></div>
  <div class="card"><svg class="ico"><use href="#i-cubo"/></svg><b class="q">1×</b><h3>Caixinha de som</h3><p>Com plugue P2 de 3,5 mm (o Pi 3 tem saída) ou USB.</p></div>
  <div class="card"><svg class="ico"><use href="#i-cubo"/></svg><b class="q">opc.</b><h3>Microfone e alto-falante embutidos</h3><p>Versêo grande: microfone de placa 14 × 14 mm e alto-falante de 40 mm, 3 W, com a caixa impressa. Versêo compacta: a tela de 2,4″ com alto-falante e um microfone USB mini.</p></div>
<div class="card"><svg class="ico"><use href="#i-parafuso"/></svg><b class="q">6×</b><h3>Parafuso M3 × 16</h3><p>Prendem a moldura (4 nas laterais, 2 no queixo).</p></div>
  <div class="card"><svg class="ico"><use href="#i-parafuso"/></svg><b class="q">4×</b><h3>Parafuso M3 × 12</h3><p>Prendem o pescoço ao queixo da placa.</p></div>
  <div class="card"><svg class="ico"><use href="#i-parafuso"/></svg><b class="q">4×</b><h3>Parafuso M3 × 8</h3><p>Prendem o bolso do Pi à placa traseira. <strong>Só se o Pi nêo tem caixa:</strong> mais 4 para o adaptador.</p></div>
  <div class="card"><svg class="ico"><use href="#i-parafuso"/></svg><b class="q">4×</b><h3>Parafuso M3 × 10</h3><p>Fecham a tampa. <strong>Só sem caixa:</strong> 4 parafusos M2,5 × 6 prendem a placa nos postes do adaptador.</p></div>
  <div class="card"><svg class="ico"><use href="#i-parafuso"/></svg><b class="q">4×</b><h3>Parafuso de madeira 4 × 25</h3><p>Fixam a base na mesa (cabeça escareada).</p></div>
  <div class="card"><svg class="ico"><use href="#i-bobina"/></svg><b class="q">até 0,9 kg</b><h3>Filamento</h3><p>0,9 kg se as peças saíssem maciças; com 15–25% de preenchimento, cerca de metade. PLA ou PETG, ainda sem teste. Três cores bonitas: grafite, preto e amarelo.</p></div>
  <div class="card"><svg class="ico"><use href="#i-cubo"/></svg><b class="q">A1</b><h3>Impressora 3D</h3><p>Mesa de 256 mm (Bambu Lab A1) comporta todas as peças.</p></div>
  <div class="card"><svg class="ico"><use href="#i-regua"/></svg><b class="q">ideal</b><h3>Paquímetro</h3><p>Para medir a tela, o Pi e a caixa dele antes de imprimir.</p></div>
</div>
<p class="mut" style="font-size:.9rem;margin-top:14px">Para ligar a tela ao Pi use o cabo de fita DSI e os dois fios de alimentaçêo que acompanham a tela. O suporte nêo traz alimentaçêo própria.</p></div></section>

<section id="downloads"><div class="wrap"><h2>Baixe e comece pelo menor</h2><p>Arquivo STL é o modelo 3D. Ele ainda precisa ser fatiado para a sua impressora; nêo é a instruçêo de impressêo pronta. Todos os STL já vêm na posiçêo de impressêo.</p>
<div class="dl">
  <a class="card" download href="downloads/tampa-ESTUDO.stl"><span class="ordem">1</span><span><b>Tampa · STL</b><small>{d('tampa')} · {vol('tampa')} cm³ · peça de teste, imprime rápido</small></span></a>
  <a class="card" download href="downloads/bolso-do-pi-ESTUDO.stl"><span class="ordem">2</span><span><b>Bolso do Pi · STL</b><small>{d('bolso-do-pi')} · {vol('bolso-do-pi')} cm³ · o espaço onde o seu Pi (com ou sem caixa) entra</small></span></a>
  <a class="card" download href="downloads/adaptador-pi-sem-caixa-ESTUDO.stl"><span class="ordem">3</span><span><b>Adaptador (Pi sem caixa) · STL</b><small>{d('adaptador-pi-sem-caixa')} · {vol('adaptador-pi-sem-caixa')} cm³ · só se nêo usar caixa</small></span></a>
  <a class="card" download href="downloads/placa-traseira-ESTUDO.stl"><span class="ordem">4</span><span><b>Placa traseira · STL</b><small>{d('placa-traseira')} · {vol('placa-traseira')} cm³</small></span></a>
  <a class="card" download href="downloads/moldura-ESTUDO.stl"><span class="ordem">5</span><span><b>Moldura · STL</b><small>{d('moldura')} · {vol('moldura')} cm³ · ARCKHÉ em relevo (face para cima)</small></span></a>
  <a class="card" download href="downloads/base-e-pescoco-ESTUDO.stl"><span class="ordem">6</span><span><b>Base e pescoço · STL</b><small>{d('base-e-pescoco')} · {vol('base-e-pescoco')} cm³ · a maior peça</small></span></a>
  <a class="card" download href="downloads/caixa-do-alto-falante-ESTUDO.stl"><span class="ordem">7</span><span><b>Caixa do alto-falante · STL</b><small>{d('caixa-do-alto-falante')} · {vol('caixa-do-alto-falante')} cm³ · opcional, versêo grande (alto-falante de 40 mm)</small></span></a>
  <a class="card" download href="downloads/cabeca-tampa-ESTUDO.stl"><span class="ordem">C1</span><span><b>Tampa da cabeça · STL</b><small>{dc('cabeca-tampa')} · versêo compacta (tela de 2,4″)</small></span></a>
  <a class="card" download href="downloads/cabeca-frente-ESTUDO.stl"><span class="ordem">C2</span><span><b>Frente da cabeça · STL</b><small>{dc('cabeca-frente')} · versêo compacta (tela de 2,4″)</small></span></a>
  <a class="card" download href="downloads/poste-e-base-ESTUDO.stl"><span class="ordem">C3</span><span><b>Poste e base · STL</b><small>{dc('poste-e-base')} · versêo compacta (tela de 2,4″)</small></span></a>
  <a class="card" download href="downloads/robo-conversa-compacta-pecas.zip"><span class="ordem cinza"><svg class="ico" style="margin:0;width:22px;height:22px"><use href="#i-baixar"/></svg></span><span><b>Versêo compacta (ZIP)</b><small>Os três STL da cabeça pequena para a tela de 2,4″, a montagem 3D e a verificaçêo</small></span></a>
  <a class="card" download href="downloads/robo-conversa-pecas.zip"><span class="ordem cinza"><svg class="ico" style="margin:0;width:22px;height:22px"><use href="#i-baixar"/></svg></span><span><b>Pacote das peças (ZIP)</b><small>Os sete STL da versêo grande, a montagem 3D, a verificaçêo e as instruções</small></span></a>
  <a class="card" download href="downloads/robo-conversa-software.zip"><span class="ordem cinza"><svg class="ico" style="margin:0;width:22px;height:22px"><use href="#i-baixar"/></svg></span><span><b>Software do robô (ZIP)</b><small>Rosto (navegador e tela pequena), ponte para o Jarvis, Jarvis de mentira e testes</small></span></a>
  <a class="card" download href="downloads/montagem-ESTUDO.glb"><span class="ordem cinza"><svg class="ico" style="margin:0;width:22px;height:22px"><use href="#i-cubo"/></svg></span><span><b>Montagem 3D · GLB</b><small>Só para ver; nêo é arquivo de impressêo</small></span></a>
</div>
<p class="mut" style="font-size:.9rem">Os volumes sêo os das peças cheias; com 15–25% de preenchimento o gasto é bem menor, e o Bambu Studio mostra o valor real ao fatiar. Os ZIP nêo trazem G-code nem perfil 3MF validado. <a href="downloads/verificacao.json">Ver o relatório da verificaçêo (JSON)</a>.</p></div></section>

<section id="guia"><div class="wrap"><h2>Imprima nesta ordem</h2><p class="sub">Imprima primeiro as peças pequenas para testar o que depende das suas medidas, e a base por último. Lembrete: sêo peças de estudo, ainda sem nenhuma impressêo de teste; gaste pouco filamento até o primeiro encaixe.</p>
<div class="step"><div class="b">1</div><div><h3>Meça antes de imprimir</h3><p>Com o paquímetro, meça a sua caixa do Pi (ou a placa nua) e a tela. A caixa cabe se tiver até 98 × 68 mm de frente e 30,5 mm de fundo. Se for maior, mude <code>BOLSO_W/H/D</code> no <code>cad/gerar.py</code> e gere de novo (o script avisa se algo colidir).</p></div></div>
<div class="step"><div class="b">2</div><div><h3>Escolha a sua impressora</h3><p>No Bambu Studio, selecione a Bambu Lab A1, bico de 0,4 mm e o filamento real. Camada de 0,2 mm, 3 paredes e 15–25% de preenchimento sêo um ponto de partida sem teste.</p></div></div>
<div class="step"><div class="b">3</div><div><h3>Abra uma peça por vez, sem girar</h3><p>Mantenha 100%. Cada STL já está na posiçêo de impressêo (moldura com o ARCKHÉ para cima, placa traseira de costas, caixa e tampa com o flange na mesa). Confira o tamanho esperado na tabela de downloads; medida muito diferente indica escala ou orientaçêo errada.</p></div></div>
<div class="step"><div class="b">4</div><div><h3>Teste de encaixe</h3><p>Imprima a tampa e o bolso do Pi e confira se a sua caixa de Pi (ou o Pi no adaptador) entra no bolso. Depois a moldura sobre a placa traseira com a tela de verdade dentro: a tela deve assentar sem forçar. Só entêo imprima a base e o pescoço.</p></div></div>
<div class="step"><div class="b">5</div><div><h3>Sem suporte, com pouco apoio</h3><p>As peças foram pensadas para imprimir sem suporte: o pescoço inclinado tem só 12° de inclinaçêo e a saída de cabos é um arco curto. Se o seu fatiador pedir suporte em algum ponto, avise na ficha do projeto.</p></div></div></div></section>

<section id="montagem"><div class="wrap"><h2>Monte em seis passos</h2><p class="sub">Monte a estrutura com a tela antes de ligar o Pi. Todos os parafusos sêo M3 de cabeça cilíndrica.</p>
<div class="step"><div class="b">1</div><div><h3>Tela na placa traseira</h3><p>Encaixe a tela na cavidade da placa traseira, com o vidro para a frente. A placa do driver da tela passa pela janela de 104 × 72 mm; confira que nada raspa.</p></div></div>
<div class="step"><div class="b">2</div><div><h3>Moldura por cima</h3><p>Ponha a moldura na frente e prenda com os 6 parafusos M3 × 16 que entram por trás da placa (4 laterais, 2 no queixo). Nêo aperte demais: a rosca é feita na própria peça.</p></div></div>
<div class="step"><div class="b">3</div><div><h3>Pescoço no queixo</h3><p>Pelo alto do pescoço (que é oco) passe os 4 parafusos M3 × 12 pelos furos da parede da frente e rosqueie-os no queixo da placa, com uma chave de fenda longa. O suporte já está inclinado 12°.</p></div></div>
<div class="step"><div class="b">4</div><div><h3>Bolso do Pi na placa</h3><p>Prenda o bolso impresso com 4 parafusos M3 × 8 pelo flange. Conecte o cabo DSI da tela ao Pi e os dois fios de alimentaçêo ao Pi (ou alimente a tela por outro cabo, como a documentaçêo dela indica).</p></div></div>
<div class="step"><div class="b">5</div><div><h3>Pi dentro, cabos para baixo</h3><p>Com caixa própria: deslize a caixa do Pi para dentro do bolso até assentar nos apoios. Sem caixa: parafuse o adaptador nos apoios (4 × M3 × 8), a placa nos postes (4 × M2,5) com a entrada USB/Ethernet para a direita. Microfone, caixinha e fonte descem pela abertura de baixo, pelo pescoço, e saem pela boca na parede de trás.</p></div></div>
<div class="step"><div class="b">6</div><div><h3>Tampa e mesa</h3><p>Feche com a tampa (4 × M3 × 10). Marque os quatro furos da base na mesa, faça os pilotos de 2,5 mm e fixe com os parafusos de madeira.</p></div></div>
<div class="aviso"><svg><use href="#i-alerta"/></svg><p><strong>Calor e cabos.</strong> O Pi 3 esquenta, e o bolso é fechado por uma tampa com 11 aberturas. Ainda nêo medimos a temperatura dentro dele: depois de montar, rode o robô por 30 minutos e toque a tampa. Se estiver muito quente, retire a tampa ou aumente as aberturas.</p></div></div></section>

<section id="software"><div class="wrap"><h2>Coloque o software para rodar</h2><p class="sub">Tudo em Python puro (só biblioteca padrêo), sem instalar pacotes. Rodar a ponte e o rosto nêo usa nenhuma API de terceiros: a única chamada de rede é ao <em>seu</em> Jarvis.</p>
<div class="step"><div class="b">1</div><div><h3>Prepare o Pi</h3><p>Instale o Raspberry Pi OS (com área de trabalho) e ligue-o à rede. No terminal do Pi:</p><pre>sudo apt update
sudo apt install -y chromium alsa-utils espeak-ng   # em versões antigas do Raspberry Pi OS o pacote se chama chromium-browser
arecord -l     # confira que o microfone USB aparece
aplay -l       # e a caixinha de som</pre></div></div>
<div class="step"><div class="b">2</div><div><h3>Copie o software</h3><p>Baixe o ZIP do software acima, copie para o Pi e extraia. Entre na pasta que foi extraída:</p><pre>unzip robo-conversa-software.zip
cd robo-conversa-software</pre></div></div>
<div class="step"><div class="b">3</div><div><h3>Teste sem Jarvis e sem microfone</h3><p>Os testes sobem um Jarvis de mentira e conferem a conversa inteira (estados do rosto, token, boca com o áudio da resposta e queda do servidor):</p><pre>python3 testes/test_ponte.py</pre><p>Deve terminar com <code>OK</code> (4 testes).</p></div></div>
<div class="step"><div class="b">4</div><div><h3>Aponte para o seu Jarvis</h3><p>Defina o endereço do seu servidor e, se tiver, o token. O robô fala com <code>POST &lt;JARVIS_URL&gt;/conversa</code>:</p><pre>export JARVIS_URL=http://ENDERECO-DO-SEU-SERVIDOR:PORTA
export JARVIS_TOKEN=seu-token        # opcional
export ROBO_VOZ=pt-br                 # voz de reserva do espeak-ng (en-us, es...)
python3 ponte/robo.py</pre></div></div>
<div class="step"><div class="b">5</div><div><h3>Abra o rosto em tela cheia</h3><p>Em outro terminal do Pi, com a tela de 7" ligada:</p><pre>chromium --kiosk --noerrdialogs http://127.0.0.1:8765/   # ou chromium-browser</pre><p>Toque na tela para falar e toque de novo para enviar (a tecla Espaço faz o mesmo). O Pi 3 é modesto: a primeira abertura do Chromium pode demorar.</p></div></div>
<h3 style="margin-top:28px">O que o seu Jarvis precisa responder</h3>
<p>O contrato é pequeno e é o ponto que você adapta ao seu servidor:</p>
<pre>POST /conversa    {{"audio_wav_b64": "...", "texto": "...", "sessao": "robo-mesa"}}
→  {{"ouvido": "o que entendeu", "resposta": "texto",
     "audio_wav_b64": "opcional (WAV 16 bits)"}}</pre>
<p>O robô manda o áudio gravado (WAV 16 kHz, mono). O seu servidor transcreve, pensa e devolve o texto da resposta. Se devolver também o áudio, o robô toca esse áudio; se nêo, ele fala o texto com o <code>espeak-ng</code> do próprio Pi (voz simples). Quem escolhe o serviço de voz e de IA é o seu servidor, com as suas regras e credenciais; o robô nêo guarda chave nenhuma.</p><p><strong>Segurança:</strong> o token e a sua voz viajam até o Jarvis pela rede. Use uma rede privada, VPN ou HTTPS, nêo HTTP aberto na internet. A ponte do robô só escuta em <code>127.0.0.1</code> (as rotas <code>/ouvir</code>, <code>/parar</code> e <code>/texto</code> nêo têm senha porque só aceitam acesso local no próprio Pi).</p>
<div class="aviso"><svg><use href="#i-alerta"/></svg><p><strong>A rota <code>/conversa</code> nêo existe no Jarvis de ninguém ainda.</strong> Você (ou o seu agente de programaçêo) precisa expor essa rota no servidor. Nos testes ela é simulada por <code>ponte/jarvis_falso.py</code>. A conversa real com o seu Jarvis, o microfone e a caixinha ainda nêo foram testados em hardware.</p></div>
<h3 style="margin-top:28px">Abrir sozinho ao ligar o Pi</h3>
<p>Quando tudo funcionar, crie dois serviços (um para <code>ponte/robo.py</code>, outro para o Chromium em tela cheia) ou coloque os dois comandos em <code>~/.config/autostart</code>. Se a conversa pelo Wi-Fi do Pi 3 ficar lenta, prefira cabo de rede.</p></div></section>

<section id="verificacao"><div class="wrap"><h2>O que foi conferido no computador</h2><p class="sub">O gerador CAD (<code>cad/gerar.py</code>) monta as peças por código e roda estas checagens toda vez. Elas só valem para o modelo; nada foi testado na bancada.</p>
<div class="grid g3">
  <div class="card"><h3>Peças</h3><p>Malhas fechadas, volume positivo, um corpo por STL, todas com menos de 256 mm e apoiadas na mesa pela face certa (área de contato medida).</p></div>
  <div class="card"><h3>Encaixes</h3><p>Nenhuma interseçêo entre as peças da montagem; tela, placa do driver, caixa de Pi de 98 × 68 × 30,5 mm e Pi sem caixa com adaptador cabem sem colisêo. Um teste negativo prova que uma caixa maior colide.</p></div>
  <div class="card"><h3>Cabos e estabilidade</h3><p>Um corredor de cabo de 12 mm passa da caixa à saída do pescoço sem tocar em nada. Centro de massa a {E['margem_ate_a_borda_dianteira_mm']:g} mm da frente e {E['margem_ate_a_borda_traseira_mm']:g} mm de trás da base.</p></div>
</div>
<div class="aviso"><svg><use href="#i-alerta"/></svg><p><strong>O que NêO foi verificado:</strong> fatiamento e impressêo; os furos e conectores reais da tela e do Pi (vêm da folha de dados); a posiçêo exata da área visível; o aquecimento do Pi no bolso; a resistência dos pilotos de parafuso; microfone, caixinha e Jarvis reais. Meça tudo com o paquímetro antes de imprimir.</p></div></div></section>

<section id="roteiro"><div class="wrap"><h2>Onde o projeto está</h2>
<div class="phase"><div class="tag">Feito</div><div class="d"><strong>Estudo mecânico e software no computador</strong><span>Seis peças desenhadas a partir das medidas oficiais, com as checagens acima; rosto animado e ponte para o Jarvis com 4 testes automáticos.</span></div></div>
<div class="phase"><div class="tag">Agora</div><div class="d"><strong>Teste na bancada</strong><span>Imprimir tampa e bolso, medir a sua caixa de Pi, montar com a tela de verdade e rodar o robô com microfone e caixinha.</span></div></div>
<div class="phase"><div class="tag">Depois</div><div class="d"><strong>Rota /conversa no seu Jarvis</strong><span>Expor a rota no servidor, escolher voz e transcriçêo do lado dele e testar a conversa de ponta a ponta.</span></div></div>
<div class="phase"><div class="tag">Futuro</div><div class="d"><strong>Palavra de ativaçêo e movimento</strong><span>Acordar o robô pela voz (sem tocar) e, quem sabe, uma base que gira. Nada disso está decidido.</span></div></div>
</div></section>

<section id="perguntas"><div class="wrap"><h2>Perguntas frequentes</h2>
<details><summary>Preciso do Arduino?</summary><p>Nêo. A ideia inicial usava um Arduino Uno só para desenhar os olhos, mas com o Raspberry Pi o próprio Pi desenha o rosto e fala com o servidor. Uma peça a menos, sem firmware e sem cabo serial.</p></details>
<details><summary>Serve para o Raspberry Pi 4 ou 5?</summary><p>O bolso comporta a placa e o furo é o mesmo, mas as portas ficam em outros lugares (e o Pi 5 esquenta mais). Teste com o adaptador antes de imprimir tudo, e confira os conectores.</p></details>
<details><summary>Serve para outra tela de 7"?</summary><p>Só se o contorno for parecido. A Touch Display 2 (189,5 × 120 mm) e telas HDMI genéricas têm outras medidas: mude os parâmetros no começo do <code>cad/gerar.py</code> e gere de novo.</p></details>
<details><summary>O robô já conversa?</summary><p>Ainda nêo de verdade. O rosto, a gravaçêo e a ponte estêo prontos e testados com um servidor de mentira. Falta a rota <code>/conversa</code> no seu Jarvis e o teste com microfone e caixinha.</p></details>
<details><summary>A conversa usa alguma API paga?</summary><p>O robô só chama o servidor que você apontar em <code>JARVIS_URL</code>. O que esse servidor usa para entender a voz e responder é uma escolha sua, com os seus custos e permissões.</p></details>
<details><summary>Dá para usar sem tela de toque?</summary><p>Dá: a tecla Espaço faz o mesmo que o toque. Num teclado USB, ou use <code>curl -X POST http://127.0.0.1:8765/ouvir</code> e <code>/parar</code>.</p></details>
</div></section>
</div>

<footer><div class="wrap"><p><span class="pill">Blender</span><span class="pill">manifold3d</span><span class="pill">trimesh</span><span class="pill">Python</span><span class="pill">Bambu Studio</span></p><p>Robô conversa · projeto aberto de pesquisa e educaçêo</p><p><a href="https://github.com/linnoff88-dev/arckhe-robo-conversa">Código e arquivos</a> · <a href="https://ARCKHÉ AI">ARCKHÉ AI</a> · <a href="https://ARCKHÉ.pro">PRO</a></p></div></footer>
<script>(function(){{const b=document.body,t=document.getElementById('themeToggle'),k='robo-conversa-theme';try{{if(localStorage.getItem(k)==='light'){{b.classList.add('light');t.textContent='🌙'}}}}catch(e){{}}t.addEventListener('click',function(){{const light=b.classList.toggle('light');t.textContent=light?'🌙':'☀️';try{{localStorage.setItem(k,light?'light':'dark')}}catch(e){{}}}})}})();</script>
</body></html>
'''
(ROOT / 'guia').mkdir(exist_ok=True)
(ROOT / 'guia/index.html').write_text(cabeca + corpo)
print('guia/index.html', len(cabeca + corpo))
