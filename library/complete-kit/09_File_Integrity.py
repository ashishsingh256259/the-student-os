"""Defensive file integrity check for files you own; no network calls."""
import hashlib
from pathlib import Path
import tempfile

def digest(path):
    h=hashlib.sha256()
    with open(path,'rb') as file:
        for block in iter(lambda:file.read(65536),b''):h.update(block)
    return h.hexdigest()

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'demo.txt'; f.write_text('original',encoding='utf-8')
        baseline=digest(f);assert digest(f)==baseline
        f.write_text('changed',encoding='utf-8');assert digest(f)!=baseline
        print('Change detected:',digest(f)!=baseline)
        print('Self-tests passed. Use only your own files. A hash alone does not prove who created a file.')
