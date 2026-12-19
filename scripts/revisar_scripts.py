#!/usr/bin/env python3
"""Revisa la sintaxis de todo el JavaScript del sitio con `node --check`:
datos.js, agua-vista.js, las funciones de /api y cada <script> sin src de index.html.
Uso: python3 scripts/revisar_scripts.py   (sale con código 1 si algo falla)"""
import glob, os, re, subprocess, sys, tempfile

raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(raiz)
archivos = ['datos.js', 'agua-vista.js'] + sorted(glob.glob('api/*.js'))
html = open('index.html', encoding='utf-8').read()
bloques = re.findall(r'<script>(.*?)</script>', html, re.S)
fallas = 0
with tempfile.TemporaryDirectory() as tmp:
    for i, b in enumerate(bloques):
        p = os.path.join(tmp, f'index_script_{i}.js'); open(p, 'w', encoding='utf-8').write(b); archivos.append(p)
    for a in archivos:
        r = subprocess.run(['node', '--check', a], capture_output=True, text=True)
        nombre = os.path.basename(a) if a.startswith(tmp) else a
        print(('✔ ' if r.returncode == 0 else '❌ ') + nombre)
        if r.returncode: fallas += 1; print(r.stderr)
# index.html no debe depender de dominios externos (todo se sirve desde el propio sitio).
for d in ('cdnjs.cloudflare.com', 'fonts.googleapis.com', 'fonts.gstatic.com'):
    for f in ('index.html', 'agua-vista.js'):
        if d in open(f, encoding='utf-8').read(): print(f'❌ {f} carga algo de {d}'); fallas += 1
print('RESULTADO:', 'OK' if not fallas else f'{fallas} error(es)')
sys.exit(1 if fallas else 0)
