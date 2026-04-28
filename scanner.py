import zipfile
import os

def scan_mods(folder):
    jars = []

    for root, _, files in os.walk(folder):
        for f in files:
            if f.endswith(".jar"):
                jars.append(os.path.join(root, f))

    return jars
