#!/usr/bin/env python3
"""ia_page.py — extraire UNE page d'un imprimé numérisé sur archive.org, sans télécharger le volume.

Le volume est un `_jp2.zip` de plusieurs centaines de Mo ; il est adressable par requêtes HTTP
`Range`, donc on lit le *central directory* en fin de fichier, puis on extrait le `.jp2` demandé et
on le convertit en PNG (macOS : `sips` — ffmpeg ne décode pas JP2 en general).

    python3 scripts/ia_page.py <identifier> <jp2numerote> [out.png] [--width 1800]

`jp2numerote` est le numéro de la **page scannée** tel qu'il apparaît dans le nom du fichier
(`<id>_0040.jp2` → 40), **1-based** : ce n'est **pas** le folio imprimé. Le folio se lit sur l'image.

    # pour connaître le décalage fichier ↔ folio, lire les tables :
    https://archive.org/download/<id>/<id>_page_numbers.json   # leafNum → pageNumber (OCR, à vérifier)
    https://archive.org/download/<id>/<id>_djvu.xml            # mots + coordonnées (résolution native)

Sortie : chemin du PNG sur stdout. Code 1 si la page est absente du zip.
"""
import argparse
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

UA = "Mozilla/5.0 (compatible; philo-vault research; contact: owner of this repository)"


def _rng(url, start, end):
    req = urllib.request.Request(url, headers={"Range": "bytes=%d-%d" % (start, end), "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def direct_url(identifier):
    """URL directe du _jp2.zip, prise dans /metadata (le /download/<id>/<f> répond 404 en HEAD)."""
    d = get_json("https://archive.org/metadata/%s" % identifier)
    server, dirn = d.get("server"), d.get("dir")
    name = next((f["name"] for f in d.get("files", []) if f["name"].endswith("_jp2.zip")), None)
    if not (server and dirn and name):
        sys.exit("pas de _jp2.zip dans le métadonnées de %s" % identifier)
    return "https://%s%s/%s" % (server, dirn, name)


class RemoteZip(io.RawIOBase):
    """Fichier ZIP lu à distance par requêtes Range (seul le central directory est relu en entier)."""

    def __init__(self, url):
        self.url = url
        # HEAD est refusé par les miroirs d'IA : on sonde la taille avec un Range de 1 octet.
        req = urllib.request.Request(url, headers={"Range": "bytes=0-0", "User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            cr = r.headers.get("Content-Range", "")
            m = re.search(r"/(\d+)$", cr)
            self.size = int(m.group(1)) if m else int(r.headers["Content-Length"])
        tail = _rng(url, max(0, self.size - 300000), self.size - 1)
        self._tail_start = self.size - len(tail)
        self._tail = tail
        self.pos = 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def seek(self, off, whence=0):
        if whence == 1:
            off = self.pos + off
        elif whence == 2:
            off = self.size + off
        self.pos = max(0, off)
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        if n < 0:
            n = self.size - self.pos
        data = self._read(self.pos, n)
        self.pos += len(data)
        return data

    def readinto(self, b):
        data = self.read(len(b))
        b[:len(data)] = data
        return len(data)

    def _read(self, off, n):
        if off >= self._tail_start:
            s = off - self._tail_start
            return self._tail[s:s + n]
        return _rng(self.url, off, off + n - 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("identifier")
    ap.add_argument("page", type=int, help="numéro de page scannée, 1-based (fichier <id>_NNNN.jp2)")
    ap.add_argument("out", nargs="?", default=None)
    ap.add_argument("--width", type=int, default=1800, help="largeur du PNG (0 = résolution native)")
    ap.add_argument("--server", default=None, help="miroir, ex. ia800509.us.archive.org")
    a = ap.parse_args()

    ident = a.identifier
    base = ("https://%s%s/%s_jp2.zip" % (a.server, "/25/items/" + ident, ident) if a.server
            else direct_url(ident))

    out = a.out or os.path.join(tempfile.gettempdir(), "%s_p%04d.png" % (ident, a.page))
    zf = zipfile.ZipFile(RemoteZip(base))
    want = "_%04d.jp2" % a.page
    name = next((n for n in zf.namelist() if n.endswith(want)), None)
    if name is None:
        sys.exit("page %d absente du zip (%d entrées ; nom cherché %s)" % (a.page, len(zf.namelist()), want))
    tmp = out + ".jp2"
    with open(tmp, "wb") as f:
        f.write(zf.read(name))
    subprocess.run(["sips", "-s", "format", "png", tmp, "--out", out], check=True, stdout=subprocess.DEVNULL)
    os.remove(tmp)
    if a.width:
        subprocess.run(["sips", "--resampleWidth", str(a.width), out, "--out", out],
                       check=True, stdout=subprocess.DEVNULL)
    print("%s  (page scannée %d ; le folio imprimé se lit sur l'image)" % (out, a.page))


if __name__ == "__main__":
    main()
