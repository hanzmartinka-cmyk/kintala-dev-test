import zipfile, sys, os
d = sys.argv[1]
def z(name, entries):
    with zipfile.ZipFile(os.path.join(d, name), "w") as f:
        for n, data, attr in entries:
            i = zipfile.ZipInfo(n); i.external_attr = attr
            f.writestr(i, data)
reg = 0o100644 << 16
z("good.zip", [("a.apk", b"x", reg), ("SHA256SUMS.txt", b"y", reg), ("COMMIT.txt", b"z", reg)])
z("traversal.zip", [("../a.apk", b"x", reg), ("SHA256SUMS.txt", b"y", reg), ("COMMIT.txt", b"z", reg)])
z("symlink.zip", [("a.apk", b"/etc/passwd", 0o120777 << 16), ("SHA256SUMS.txt", b"y", reg), ("COMMIT.txt", b"z", reg)])
z("extra.zip", [("a.apk", b"x", reg), ("SHA256SUMS.txt", b"y", reg), ("COMMIT.txt", b"z", reg), ("evil.sh", b"q", reg)])
z("subdir.zip", [("sub/a.apk", b"x", reg), ("SHA256SUMS.txt", b"y", reg), ("COMMIT.txt", b"z", reg)])
z("missing.zip", [("a.apk", b"x", reg), ("SHA256SUMS.txt", b"y", reg)])
z("big.zip", [("a.apk", b"x" * 5000, reg), ("SHA256SUMS.txt", b"y", reg), ("COMMIT.txt", b"z", reg)])
z("dup.zip", [("a.apk", b"x", reg), ("a.apk", b"x", reg), ("SHA256SUMS.txt", b"y", reg)])
