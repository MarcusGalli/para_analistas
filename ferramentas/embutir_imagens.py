"""Gera uma copia do HTML com as imagens locais embutidas (base64), para enviar como arquivo unico.

Uso: uv run ferramentas/embutir_imagens.py <fonte.html> [saida.html]
Saida padrao: <fonte>-envio.html (gitignored).
"""
import base64, mimetypes, pathlib, re, sys
from urllib.parse import unquote

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_name(src.stem + "-envio.html")


def embutir(m):
    caminho = m.group(1)
    if caminho.startswith(("data:", "http:", "https:")):
        return m.group(0)
    f = (src.parent / unquote(caminho)).resolve()
    if not f.is_file():
        sys.exit(f"imagem nao encontrada: {f}")
    tipo = mimetypes.guess_type(f.name)[0] or "image/png"
    return f'src="data:{tipo};base64,{base64.b64encode(f.read_bytes()).decode()}"'


html, n = re.subn(r'src="([^"]+)"', embutir, src.read_text(encoding="utf-8"))
out.write_text(html, encoding="utf-8")
print(f"{out} — {n} imagens, {out.stat().st_size // 1024} KB")
