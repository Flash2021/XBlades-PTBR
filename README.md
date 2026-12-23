# X-Blades — Tradução PT-BR

**Tradução PT-BR: Flash21** · versão 1.0 · para a versão Steam do jogo

## Baixar

O **instalador ainda não está disponível**: ele vai aparecer na página de [Releases](https://github.com/Flash2021/XBlades-PTBR/releases). Por enquanto, este repositório tem os arquivos da tradução, e dá para gerar a tradução a partir deles (veja abaixo).

## Sobre a tradução

Tradução para português do Brasil feita a partir do **japonês**, com o russo (idioma original do jogo) como conferência.

- Menus, opções, tutoriais, dicas e avisos
- Legendas das cenas e das falas nas lutas
- Habilidades, bestiário e diário
- A janela de configurações que abre antes do jogo

O português entra como **idioma novo** em Opções > Idioma: nenhum outro idioma é substituído. Continuam no original o manual em PDF e o que a Steam mostra fora do jogo.

## Apoie o tradutor

A tradução é **gratuita**. Se ela te ajudou e você quiser apoiar o trabalho (totalmente opcional):

**LivePix: https://livepix.gg/flash21**

<img src="apoio_livepix.png" alt="QR code do LivePix de Flash21" width="220">

## O que tem neste repositório

| Pasta | Conteúdo |
|---|---|
| `traducao/pt/` | A tradução (`número da linha\|texto`) |
| `traducao/fonte/` | Os textos originais usados na tradução: japonês (J), russo (R) e inglês |
| `docs/` | Glossário, decisões de tradução e amostra |
| `ferramentas/` | Scripts Python (leitura e gravação do `ob.vromfs.bin`, leitura da fonte, montagem e conferência) |

![Amostra da tradução no jogo](docs/amostra.jpg)

Encontrou um erro? Abra uma *issue* dizendo onde aparece e como está.

## Como gerar a tradução a partir do código

Requer Python 3.12 e o jogo instalado, com os arquivos originais. Execute na pasta do repositório.

1. `python ferramentas/monta.py "<pasta do jogo>"` — cria `ob.vromfs.bin` e `launcher.dat` em `saida/novo/` e confere códigos, letras da fonte e larguras.
2. Guarde uma cópia dos dois arquivos originais e ponha os novos na pasta do jogo.
3. Abra o jogo e escolha "Português" na janela de configurações ou em Opções > Idioma.

`python ferramentas/lado.py voice subtitles` mostra o japonês e o português lado a lado.

A opção de voz "Japonês" aparece no menu, mas os áudios japoneses **não fazem parte deste repositório**. Sem eles, deixe a voz em outro idioma.

Para voltar ao original, devolva os dois arquivos guardados ou use "Verificar integridade dos arquivos" na Steam.

## Aviso

Tradução feita por fã, gratuita e sem vínculo com as empresas detentoras do jogo.
Os direitos do jogo, dos textos originais e das imagens pertencem à Gaijin Entertainment e à TopWare Interactive.
Este repositório não contém o jogo: é preciso ter a versão Steam original.
