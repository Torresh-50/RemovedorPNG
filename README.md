# Ferramentas de imagem e arquivos

Página web que remove o fundo de uma imagem por cor. Funciona direto no navegador, sem instalar nada e sem enviar a imagem para a internet.

## Como usar

1. Escolha, arraste ou cole (Ctrl+V) uma imagem.
2. A cor do fundo é detectada pelos cantos. Clique na imagem original para escolher outra cor.
3. Ajuste a **Tolerância** e **Suavizar bordas**.
4. Clique em **Baixar PNG sem fundo**.

Funciona melhor com fundos de uma cor só (branco, verde, cinza).

## Publicar no GitHub Pages

1. Envie `index.html` e `README.md` para a raiz do repositório.
2. Em **Settings → Pages**, escolha **Deploy from a branch**, branch `main`, pasta `/ (root)`.
3. O site fica em `https://SEU-USUARIO.github.io/NOME-DO-REPOSITORIO/`.

## Recursos da página

- Remoção por cor com tolerância, suavização e limpeza de halo.
- Retoque manual com pincel (apagar e restaurar) e botão para ver o original.
- Exportação com corte do espaço vazio e fundo colorido opcional.
- Lote: escolha várias imagens e baixe tudo em um ZIP.
- Mostra as dimensões e o tamanho do arquivo (original e resultado).

## Versão com IA (Python)

Para fundos complexos (fotos de pessoas, objetos, ambientes), use `remover_fundo_ia.py`:

```
pip install "rembg[cpu]" pillow
python remover_fundo_ia.py foto.jpg
python remover_fundo_ia.py fotos/ -o saida/ --cortar --fundo "#ffffff"
```

Na primeira execução o modelo é baixado automaticamente (cerca de 170 MB).

## Aba Arquivos

Ferramentas de PDF que rodam no navegador: juntar, dividir, rodar, organizar, números de página, marca d'água, recortar, JPG para PDF, PDF para JPG, comprimir, PDF para Markdown, assinar, editar (texto e retângulos) e ocultar trechos de forma permanente.

Ferramentas que precisam de servidor (Word/Excel/PowerPoint, senha, OCR, IA etc.) aparecem na lista como "Em breve".
