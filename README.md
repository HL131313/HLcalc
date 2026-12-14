# HL Calc

Calculadora leve feita em Python + Pygame para telas **640x480** a **15 FPS**, voltada para **Mini Plus** e **Mini** rodando **Onion OS**.

## Instalação (Sem Release)
Este projeto **não possui Release** no GitHub. Para instalar:
1. Baixe o código fonte diretamente pelo repositório (**Code -> Download ZIP** ou `git clone`).
2. Copie a pasta do aplicativo para a pasta **`apps`** do cartão SD do seu portátil com **Onion OS**.

## Funcionalidades
* Navegação por grade com os botões do portátil.
* 12 paletas de cores salvas automaticamente em JSON (`L2` ou `Tab`).
* Suporte a áudio opcional (`music.ogg`, `music.wav` ou `music.mp3`) com mute/unmute (`Y`).
* Símbolos de divisão e subtração desenhados diretamente na tela para evitar falhas de fonte.
* Suporte a fonte externa (`fonte.ttf`, `HackNerdFontMono-Regular.ttf`, `HackNerdFont-Regular.ttf` ou `font.ttf`) na pasta do app, com fallback automático.

## Controles
* **D-Pad / Setas:** navegar pela grade
* **A / Enter:** confirmar botão / calcular
* **X:** apagar último caractere
* **Y:** mutar/desmutar música (quando houver arquivo de áudio na pasta)
* **L2 / Tab:** alternar e salvar tema de cores
* **B:** sair e salvar configuração
