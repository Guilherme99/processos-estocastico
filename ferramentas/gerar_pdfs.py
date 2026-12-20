# -*- coding: utf-8 -*-
"""Gera o PDF dos tres relatorios e o ZIP de entrega do TC3.

Uso (a partir de qualquer pasta):

    python ferramentas/gerar_pdfs.py            # PDFs + ZIP
    python ferramentas/gerar_pdfs.py --so-pdf   # so os PDFs
    python ferramentas/gerar_pdfs.py --conferir # so o diagnostico, sem gerar nada

Como funciona: nbconvert exporta o notebook para HTML autocontido (imagens
embutidas, MathJax para as equacoes), o HTML recebe um CSS de impressao e o
Chrome em modo headless imprime o resultado em PDF. Nao exige LaTeX.

Os reprodutores de audio viram uma nota de texto, porque player nao imprime.

Requisitos: nbconvert, pypdf, Google Chrome. Instale o que faltar com
    pip install nbconvert pypdf
"""
import argparse
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

NOTEBOOKS = [
    ('03_TC3/TC3_ProcessosEstocasticos.ipynb',                    'TC3_ProcessosEstocasticos'),
    ('01_tutorial_ARp/Tutorial_AR2_YuleWalker.ipynb',             'Tutorial_AR2_YuleWalker'),
    ('02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.ipynb', 'Tutorial_Filtragem_PassaBaixa'),
]

CHROME_CANDIDATOS = [
    r'C:/Program Files/Google/Chrome/Application/chrome.exe',
    r'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    r'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    '/usr/bin/google-chrome',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
]

NOTA_AUDIO = (
    '<div style="border:1px solid #bbb;border-radius:4px;padding:6px 10px;'
    'margin:4px 0;font-family:sans-serif;font-size:0.85em;color:#444;'
    'background:#f6f6f6;">&#9654;&nbsp;<i>Reprodutor de &aacute;udio (interativo). '
    'O arquivo <code>.wav</code> correspondente acompanha o ZIP entregue no SIGAA '
    'e est&aacute; no reposit&oacute;rio GitHub.</i></div>'
)

CSS_IMPRESSAO = """
<style>
@page { size: A4; margin: 14mm 12mm 16mm 12mm; }
@media print {
  html, body { background: #fff !important; }
  img, .jp-RenderedImage, .jp-OutputArea-output { break-inside: avoid; page-break-inside: avoid; }
  img { max-width: 100% !important; height: auto !important; }
  h1, h2, h3, h4 { break-after: avoid; page-break-after: avoid; }
  pre, .jp-InputArea-editor, .CodeMirror, .highlight pre {
    white-space: pre-wrap !important; word-break: break-word !important; overflow: visible !important;
  }
  tr, td, th { break-inside: avoid; }
  a[href]:after { content: "" !important; }
}
body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
</style>
"""

LEIAME = """3o TRABALHO COMPUTACIONAL - PROCESSOS ESTOCASTICOS (2026.2 - Turma 01)
Professor: Dr. Guilherme de Alencar Barreto
Aluno: (preencher nome e matricula)

CONTEUDO DESTE ZIP
------------------
TC3_ProcessosEstocasticos.pdf    Relatorio completo (estilo Jupyter notebook).
TC3_ProcessosEstocasticos.ipynb  Notebook executavel, autocontido.
audios/01_sinal_sem_ruido.wav    Q2.2 - sinal x(t) original.
audios/02_sinal_com_ruido.wav    Q2.2 - sinal + AWGN (sigma^2 = 0,01).
audios/03a_media_movel_L1_degenerado.wav  Q2.3 - media movel no L otimo da
                                 busca em grade, L = 1. Esse otimo e
                                 DEGENERADO: a janela unitaria nao filtra, e
                                 o arquivo e bit a bit igual ao 02 acima. Fica
                                 no ZIP justamente por ser o resultado da
                                 busca, e a discussao do relatorio explica por
                                 que nao filtrar vence neste sinal.
audios/03b_media_movel_L3.wav    Q2.3 - melhor media movel que de fato filtra
                                 (L = 3, SNR 2,19 dB).
audios/04_filtrado_butterworth_pb.wav Q2.3 - saida do passa-baixa Butterworth.
audios/05_filtrado_passa_faixa.wav    Q2.3 - saida do passa-faixa (discussao).

EXECUCAO
--------
O notebook e autocontido: nao exige nenhum arquivo externo, pois todos os
sinais sao gerados por formula. Para executar no Google Colab, abra-o pelo
repositorio ou faca upload do .ipynb e use "Ambiente de execucao > Executar tudo".
Dependencias (numpy, scipy, matplotlib) ja vem pre-instaladas no Colab.

Repositorio com os tres trabalhos da disciplina:
https://github.com/Guilherme99/processos-estocastico

DECLARACAO DE USO DE IA
-----------------------
O relatorio traz, ao final, o formulario do Anexo I da Portaria no 36/PRPPG/UFC
(30/09/2025) preenchido.
"""

ITENS_ZIP = [
    ('03_TC3/TC3_ProcessosEstocasticos.pdf',   'TC3_ProcessosEstocasticos.pdf'),
    ('03_TC3/TC3_ProcessosEstocasticos.ipynb', 'TC3_ProcessosEstocasticos.ipynb'),
    ('03_TC3/Q2_2_audios/01_sinal_sem_ruido.wav',             'audios/01_sinal_sem_ruido.wav'),
    ('03_TC3/Q2_2_audios/02_sinal_com_ruido.wav',             'audios/02_sinal_com_ruido.wav'),
    ('03_TC3/Q2_3_filtragem/03a_media_movel_L1_degenerado.wav', 'audios/03a_media_movel_L1_degenerado.wav'),
    ('03_TC3/Q2_3_filtragem/03b_media_movel_L3.wav',          'audios/03b_media_movel_L3.wav'),
    ('03_TC3/Q2_3_filtragem/04_filtrado_butterworth_pb.wav',  'audios/04_filtrado_butterworth_pb.wav'),
    ('03_TC3/Q2_3_filtragem/05_filtrado_passa_faixa.wav',     'audios/05_filtrado_passa_faixa.wav'),
]


def achar_chrome():
    for c in CHROME_CANDIDATOS:
        if Path(c).exists():
            return c
    sys.exit('ERRO: nao encontrei o Chrome. Edite CHROME_CANDIDATOS neste script.')


def conferir(rel):
    """Diagnostico do notebook antes de virar PDF."""
    import json
    nb = json.loads((RAIZ / rel).read_text(encoding='utf-8'))
    codigo = [c for c in nb['cells'] if c['cell_type'] == 'code']
    sem_saida = [i for i, c in enumerate(codigo) if not c.get('outputs')]
    erros = sum(1 for c in codigo for o in c.get('outputs', [])
                if o.get('output_type') == 'error')
    texto = '\n'.join(''.join(c['source']) for c in nb['cells'])
    return {
        'celulas_codigo': len(codigo),
        'sem_saida': sem_saida,
        'erros': erros,
        'preencher': texto.count('(preencher'),
        'rascunho': texto.count('\u26a0'),
    }


def gerar_pdf(rel, nome, chrome, tmp):
    nb = RAIZ / rel
    subprocess.run([sys.executable, '-m', 'nbconvert', '--to', 'html', '--template', 'lab',
                    '--embed-images', '--output-dir', str(tmp), '--output', nome + '.html', str(nb)],
                   cwd=str(nb.parent), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    html = (tmp / (nome + '.html')).read_text(encoding='utf-8')
    html, n_audio = re.subn(r'<audio\b.*?</audio>', NOTA_AUDIO, html, flags=re.S)
    i = html.rfind('</head>')
    if i < 0:
        sys.exit('ERRO: HTML gerado sem </head> em ' + nome)
    html = html[:i] + CSS_IMPRESSAO + html[i:]
    fonte = tmp / (nome + '_print.html')
    fonte.write_text(html, encoding='utf-8')

    pdf = RAIZ / Path(rel).parent / (nome + '.pdf')
    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-sandbox',
                    '--no-pdf-header-footer', '--virtual-time-budget=60000',
                    '--run-all-compositor-stages-before-draw',
                    '--print-to-pdf=' + str(pdf).replace('\\', '/'),
                    'file:///' + str(fonte).replace('\\', '/')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not pdf.exists():
        sys.exit('ERRO: o Chrome nao gerou ' + str(pdf))
    return pdf, n_audio


def gerar_zip():
    destino = RAIZ / 'TC3_ProcessosEstocasticos_ENTREGA.zip'
    faltando = [p for p, _ in ITENS_ZIP if not (RAIZ / p).exists()]
    if faltando:
        sys.exit('ERRO: arquivos ausentes para o ZIP:\n  ' + '\n  '.join(faltando))
    with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr('LEIA-ME.txt', LEIAME.encode('utf-8'))
        for p, arc in ITENS_ZIP:
            z.write(RAIZ / p, arc)
    return destino


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--so-pdf', action='store_true', help='nao gera o ZIP de entrega')
    ap.add_argument('--conferir', action='store_true', help='so o diagnostico, sem gerar nada')
    ap.add_argument('--apenas', metavar='TRECHO',
                    help='processa so os notebooks cujo caminho contem TRECHO '
                         '(ex.: --apenas 01_tutorial_ARp). Implica --so-pdf.')
    args = ap.parse_args()

    global NOTEBOOKS
    if args.apenas:
        NOTEBOOKS = [(r, n) for r, n in NOTEBOOKS if args.apenas in r]
        if not NOTEBOOKS:
            ap.error('nenhum notebook casa com %r' % args.apenas)
        args.so_pdf = True

    print('=' * 72)
    print('DIAGNOSTICO DOS NOTEBOOKS')
    print('=' * 72)
    bloqueia = False
    for rel, nome in NOTEBOOKS:
        d = conferir(rel)
        print('\n%s' % rel)
        print('   celulas de codigo : %d' % d['celulas_codigo'])
        if d['erros']:
            print('   ERROS de execucao : %d   <-- o PDF vai sair com os erros dentro' % d['erros'])
            bloqueia = True
        if d['sem_saida']:
            print('   SEM SAIDA         : %d celula(s), indice %s' % (len(d['sem_saida']), d['sem_saida']))
            print('                       o PDF sai sem esses resultados; reexecute o notebook')
            bloqueia = True
        if not d['erros'] and not d['sem_saida']:
            print('   execucao          : ok, todas as celulas com saida e sem erro')
        print('   "(preencher"      : %d ocorrencia(s)%s'
              % (d['preencher'], '  <-- nome/matricula ainda em branco' if d['preencher'] else ''))
        print('   avisos de rascunho: %d' % d['rascunho'])

    if args.conferir:
        return
    if bloqueia:
        print('\nAVISO: ha notebooks com erro ou sem saida. Gerando assim mesmo.\n')

    chrome = achar_chrome()
    print('\n' + '=' * 72)
    print('GERANDO OS PDFs')
    print('=' * 72)
    try:
        import pypdf
    except ImportError:
        sys.exit('ERRO: falta o pypdf.  pip install pypdf')

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for rel, nome in NOTEBOOKS:
            pdf, n_audio = gerar_pdf(rel, nome, chrome, tmp)
            r = pypdf.PdfReader(str(pdf))
            imgs = sum(len(p.images) for p in r.pages)
            print('  %-34s %3d paginas | %2d figuras | %d audio(s) -> nota | %5.2f MB'
                  % (nome, len(r.pages), imgs, n_audio, pdf.stat().st_size / 1e6))

    if not args.so_pdf:
        print('\n' + '=' * 72)
        print('ZIP DE ENTREGA DO TC3')
        print('=' * 72)
        z = gerar_zip()
        print('  %s  (%.2f MB)' % (z, z.stat().st_size / 1e6))

    print('\nPronto.')


if __name__ == '__main__':
    main()
