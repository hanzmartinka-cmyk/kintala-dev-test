#!/usr/bin/env python3
"""Defensive extraction of the build artifact: exactly the expected flat file names, no directories, no symlinks, no path tricks,
bounded size. Files are written by name into OUTDIR (never via extractall). Usage: safe_unzip.py ZIP OUTDIR MAXBYTES name1 name2 ..."""
import os, stat, sys, zipfile

def main():
    zpath, outdir, maxbytes = sys.argv[1], sys.argv[2], int(sys.argv[3])
    expected = sorted(sys.argv[4:])
    with zipfile.ZipFile(zpath) as z:
        infos = z.infolist()
        names = sorted(i.filename for i in infos)
        if names != expected:
            sys.exit("unexpected-files: " + ",".join(names))
        total = 0
        for i in infos:
            n = i.filename
            if n.endswith("/") or "/" in n or "\\" in n or n.startswith(".") or ".." in n or "\x00" in n:
                sys.exit("unsafe-name: " + n)
            mode = i.external_attr >> 16
            if mode and (stat.S_ISLNK(mode) or stat.S_ISDIR(mode) or not stat.S_ISREG(mode)):
                sys.exit("not-a-regular-file: " + n)
            total += i.file_size
            if total > maxbytes:
                sys.exit("too-large")
        os.makedirs(outdir, exist_ok=True)
        for i in infos:
            dest = os.path.join(outdir, i.filename)
            written = 0
            with z.open(i) as src, open(dest, "xb") as dst:
                while True:
                    chunk = src.read(1 << 20)
                    if not chunk:
                        break
                    written += len(chunk)
                    if written > maxbytes:
                        sys.exit("too-large")
                    dst.write(chunk)

main()
