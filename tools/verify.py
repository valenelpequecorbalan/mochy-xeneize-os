"""Re-open the built zip and check it the way Mochy would read it."""
import io
import json
import re
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT / "xeneize-os.mochyymodule.zip"

with ZipFile(ZIP) as z:
    names = z.namelist()
    print("Entradas:", len(names))
    for n in names:
        print(" ", n, z.getinfo(n).file_size)

    manifest = json.loads(z.read("manifest.json"))
    print("\nID:", manifest["id"], "| versión:", manifest["version"])

    refs = [manifest["icon"], manifest["banner"], manifest["glass"]["shader"],
            manifest["font"]["regular"], manifest["font"]["bold"]]
    for p in refs:
        assert p in names, f"Falta en el zip: {p}"
    print("Archivos referenciados: OK")

    for p in (manifest["icon"], manifest["banner"]):
        with Image.open(io.BytesIO(z.read(p))) as im:
            print(f"Imagen {p}: {im.size} {im.format}")
            assert im.size == ((512, 512) if "icon" in p else (1200, 600))

    for p in (manifest["font"]["regular"], manifest["font"]["bold"]):
        data = z.read(p)
        assert data[:4] in (b"\x00\x01\x00\x00", b"true", b"OTTO"), p
        print(f"Fuente {p}: {len(data)} bytes, cabecera OK")

    shader = z.read(manifest["glass"]["shader"]).decode()
    assert len(shader.encode()) < 64 * 1024
    assert not re.search(r"\b(while|do)\s*\(", shader)
    loops = len(re.findall(r"\bfor\s*\(", shader))
    assert loops <= 6
    declared = set(re.findall(r"uniform\s+\w+\s+(\w+)\s*;", shader))
    declared |= set(re.findall(r"layout\(color\)\s+uniform\s+\w+\s+(\w+)\s*;", shader))
    uniforms = set(manifest["glass"]["uniforms"])
    assert uniforms <= declared, f"Uniforms sin declarar: {uniforms - declared}"
    assert "half4 main(float2 p)" in shader
    print(f"Shader: {len(shader)} chars, {loops} loops, uniforms {sorted(uniforms)} OK")

    assert manifest["look"]["playerStyle"] == "MODULE"
    assert len(manifest["player"]["blocks"]) <= 40
    assert len(manifest["pages"]) <= 20
    print("Manifest: player/páginas dentro de los límites")

print("\nVerificación OK")
