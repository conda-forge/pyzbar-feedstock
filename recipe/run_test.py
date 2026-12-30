"""Decode upstream's test images with the zbar library."""

from pathlib import Path

from PIL import Image

from pyzbar.pyzbar import decode

EXPECTED = {
    "code128.png": [("CODE128", b"Foramenifera"), ("CODE128", b"Rana temporaria")],
    "qrcode.png": [("QRCODE", b"Thalassiodracon")],
    "empty.png": [],
}

for name, expected in EXPECTED.items():
    symbols = decode(Image.open(Path("pyzbar", "tests", name)))
    found = sorted((symbol.type, symbol.data) for symbol in symbols)
    assert found == expected, (name, found)
    print(name, found)
