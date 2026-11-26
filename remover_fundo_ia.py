"""Remove o fundo de imagens com IA (rembg). Aceita um arquivo ou uma pasta.

Instalação:  pip install "rembg[cpu]" pillow
Exemplos:
  python remover_fundo_ia.py foto.jpg
  python remover_fundo_ia.py fotos/ -o saida/ --cortar --fundo "#ffffff"
"""
import argparse
from pathlib import Path
from PIL import Image
from rembg import new_session, remove

EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", help="arquivo de imagem ou pasta")
    ap.add_argument("-o", "--saida", default="saida", help="pasta de saída (padrão: saida)")
    ap.add_argument("--modelo", default="u2net", help="modelo do rembg (ex.: u2net, isnet-general-use)")
    ap.add_argument("--cortar", action="store_true", help="corta o espaço vazio ao redor do objeto")
    ap.add_argument("--fundo", help="cor de fundo, ex.: #ffffff (padrão: transparente)")
    args = ap.parse_args()

    entrada, saida = Path(args.entrada), Path(args.saida)
    arquivos = [entrada] if entrada.is_file() else sorted(p for p in entrada.iterdir() if p.suffix.lower() in EXT)
    if not arquivos:
        raise SystemExit("Nenhuma imagem encontrada.")
    saida.mkdir(parents=True, exist_ok=True)
    sessao = new_session(args.modelo)  # na 1ª vez baixa o modelo (cerca de 170 MB)

    for i, arq in enumerate(arquivos, 1):
        try:
            img = remove(Image.open(arq).convert("RGBA"), session=sessao)
            if args.cortar and (caixa := img.getchannel("A").getbbox()):
                img = img.crop(caixa)
            if args.fundo:
                base = Image.new("RGBA", img.size, args.fundo)
                base.alpha_composite(img)
                img = base
            destino = saida / f"{arq.stem}-sem-fundo.png"
            img.save(destino)
            print(f"[{i}/{len(arquivos)}] {destino}  {img.width}x{img.height}px")
        except Exception as e:
            print(f"[{i}/{len(arquivos)}] erro em {arq.name}: {e}")

if __name__ == "__main__":
    main()
