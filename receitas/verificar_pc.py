# arquivo: verificar_pc.py
# 🩺 Verificar o computador — Mostra se tem Python, Node, npm e Git, e o espaço livre. Não muda nada.
# Feito para o AI Studio (▶ Rodar). Funciona sem IA.
import os, sys, shutil, subprocess, time
WIN = os.name == "nt"
try: sys.stdout.reconfigure(errors="replace"); sys.stderr.reconfigure(errors="replace")
except Exception: pass
CASA = os.path.expanduser("~")
DOWN = next((p for p in [os.path.join(CASA, "Downloads"), os.path.join(CASA, "storage", "downloads"), "/sdcard/Download"] if os.path.isdir(p)), CASA)
def escolher(titulo, tipos=None, varios=False, pasta=False):
    """Abre a janelinha do Windows para escolher. Sem janelinha (celular), devolve None."""
    try:
        import tkinter as tk
        from tkinter import filedialog
        r = tk.Tk(); r.withdraw(); r.attributes("-topmost", True)
        if pasta: v = filedialog.askdirectory(title=titulo, initialdir=DOWN)
        elif varios: v = list(filedialog.askopenfilenames(title=titulo, initialdir=DOWN, filetypes=tipos or [("Todos", "*.*")]))
        else: v = filedialog.askopenfilename(title=titulo, initialdir=DOWN, filetypes=tipos or [("Todos", "*.*")])
        r.destroy()
        return v or None
    except Exception:
        return None
def abrir_pasta(p):
    try:
        if WIN: os.startfile(p)
        elif shutil.which("termux-open"): subprocess.run(["termux-open", p])
    except Exception: pass
def garantir(pacote, modulo=None):
    try:
        return __import__(modulo or pacote)
    except ImportError:
        print("Instalando", pacote, "(só desta vez)...")
        subprocess.run([sys.executable, "-m", "pip", "install", "--user", "--quiet", pacote])
        return __import__(modulo or pacote)

import platform
print("== Verificando o aparelho ==")
print("Sistema:", platform.system(), platform.release())
print("Pasta de downloads:", DOWN)
for nome, cmd in [("Python", "python"), ("Node", "node"), ("npm", "npm"), ("Git", "git")]:
    cam = shutil.which(cmd) or (shutil.which("py") if cmd == "python" else None)
    if not cam:
        print("  FALTA  ", nome); continue
    try:
        v = subprocess.run([cam, "--version"], capture_output=True, text=True, timeout=20, shell=False).stdout.strip() or "?"
    except Exception as e:
        v = "achei, mas não respondeu (" + str(e)[:60] + ")"
    print("  OK     ", nome.ljust(7), v.splitlines()[0] if v else "")
try:
    t, u, l = shutil.disk_usage(CASA)
    print("Espaço livre: %.1f GB de %.1f GB" % (l / 1e9, t / 1e9))
except Exception: pass
print("\nO que FALTA dá para instalar de graça:")
print("  Node (para converter projetos da Replit): https://nodejs.org")
print("  Git: https://git-scm.com")
print("PRONTO")
