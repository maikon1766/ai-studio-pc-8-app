# arquivo: certificado_chave.py
# 🔐 Certificado → chave (PEM) — Escolha o certificado digital A1 (.pfx/.p12) e digite a senha: mostra titular, validade (se venceu) e grava certificado.pem + chave privada em PEM na pasta sk/certificado do computador. Nada sai do computador.
# Feito para o AI Studio / Mini SK (▶ Rodar). Funciona sem IA.
import os, sys, shutil, subprocess, time
WIN = os.name == "nt"
try: sys.stdout.reconfigure(errors="replace"); sys.stderr.reconfigure(errors="replace")
except Exception: pass
CASA = os.path.expanduser("~")
DOWN = os.environ.get("SK_DOWN") or next((p for p in [os.path.join(CASA, "Downloads"), os.path.join(CASA, "storage", "downloads"), "/sdcard/Download"] if os.path.isdir(p)), CASA)
def escolher(titulo, tipos=None, varios=False, pasta=False):
    """Abre a janelinha do Windows para escolher. No AI Studio do celular, usa os arquivos que você escolheu antes de rodar."""
    e = os.environ.get("SK_ESCOLHIDOS")
    if e:
        import json as _j
        l = _j.loads(e)
        if pasta: return os.path.dirname(l[0]) if l else None
        if tipos and l:
            pats = [p.lower() for t in tipos for p in t[1].split()]
            l2 = [x for x in l if "*.*" in pats or (os.path.splitext(x)[1] and ("*" + os.path.splitext(x)[1].lower()) in pats)]
            if l2: l = l2
            else: return [] if varios else None
        return l if varios else (l[0] if l else None)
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

import re
print("🔐 Certificado digital (.pfx / .p12) → chave e certificado em PEM")
print("   A senha e a chave ficam SÓ neste computador. Não mande esses arquivos para ninguém, nem para IA, nem para o GitHub.\n")
try: garantir("cryptography")
except Exception: print("Não consegui instalar o 'cryptography'. No PC: py -m pip install cryptography · No Termux: pkg install python-cryptography"); print("PRONTO"); sys.exit()
from cryptography.hazmat.primitives.serialization import pkcs12, Encoding, PrivateFormat, NoEncryption, BestAvailableEncryption
from cryptography import x509
pfx = escolher("Escolha o certificado (.pfx ou .p12)", [("Certificado", "*.pfx *.p12"), ("Todos", "*.*")])
if not pfx:
    achou = [os.path.join(r, f) for base in [DOWN, os.path.join(CASA, "Desktop"), os.path.join(CASA, "Documents")] if os.path.isdir(base) for r, _, fs in os.walk(base) for f in fs if f.lower().endswith((".pfx", ".p12"))][:20]
    if not achou: print("Não achei nenhum .pfx/.p12 em Downloads, Área de Trabalho ou Documentos."); print("PRONTO"); sys.exit()
    for i, a in enumerate(achou, 1): print(" %d) %s" % (i, a))
    try: pfx = achou[int(input("Número do certificado: ").strip()) - 1]
    except Exception: print("Número inválido."); print("PRONTO"); sys.exit()
print("Certificado:", pfx)
def pedir_senha():
    try:
        import tkinter as tk
        from tkinter import simpledialog
        r = tk.Tk(); r.withdraw(); r.attributes("-topmost", True)
        s = simpledialog.askstring("Senha do certificado", "Senha do certificado (a mesma que você usa para instalar):", show="*", parent=r); r.destroy()
        if s is not None: return s
    except Exception: pass
    import getpass
    return getpass.getpass("Senha do certificado (não aparece enquanto digita): ")
dados = open(pfx, "rb").read()
for tentativa in range(3):
    senha = pedir_senha()
    try:
        chave, cert, extras = pkcs12.load_key_and_certificates(dados, (senha or "").encode("utf-8")); break
    except ValueError:
        print("❌ Senha errada (ou arquivo estragado). Tente de novo.")
else:
    print("Desisti depois de 3 tentativas."); print("PRONTO"); sys.exit()
if not chave or not cert: print("❌ Este arquivo não tem chave privada (é só o certificado público)."); print("PRONTO"); sys.exit()
cn = cert.subject.get_attributes_for_oid(x509.NameOID.COMMON_NAME); cn = cn[0].value if cn else ""
nome, _, doc = cn.partition(":")
try: ini, fim = cert.not_valid_before_utc, cert.not_valid_after_utc
except AttributeError: ini, fim = cert.not_valid_before, cert.not_valid_after
import datetime
agora = datetime.datetime.now(datetime.timezone.utc) if fim.tzinfo else datetime.datetime.utcnow()
dias = (fim - agora).days
print("\n👤 Titular:", nome.strip() or cn, ("· CPF/CNPJ " + doc) if doc else "")
print("🏛 Emissor:", cert.issuer.rfc4514_string()[:120])
print("📅 Válido de %s até %s" % (ini.strftime("%d/%m/%Y"), fim.strftime("%d/%m/%Y")), "— ✅ VÁLIDO (faltam %d dias)" % dias if dias >= 0 else "— ❌ VENCIDO há %d dias (não serve mais para o PDPJ/PJe)" % -dias)
pasta = os.path.join(CASA, "sk", "certificado", re.sub(r"[^\w.-]+", "_", os.path.splitext(os.path.basename(pfx))[0]))
os.makedirs(pasta, exist_ok=True)
def gravar(n, b):
    p = os.path.join(pasta, n); open(p, "wb").write(b)
    try: os.chmod(p, 0o600)
    except Exception: pass
    return p
gravar("certificado.pem", cert.public_bytes(Encoding.PEM))
if extras: gravar("cadeia.pem", b"".join(c.public_bytes(Encoding.PEM) for c in extras))
gravar("chave-privada-protegida.pem", chave.private_bytes(Encoding.PEM, PrivateFormat.PKCS8, BestAvailableEncryption((senha or "x").encode("utf-8"))))
PERG = "Gravar também a chave SEM senha?\n(Alguns programas, como o gerador de token do PDPJ, só aceitam assim. Ela fica só neste computador.)"
def sim_nao(t):
    try:
        import tkinter as tk
        from tkinter import messagebox
        r = tk.Tk(); r.withdraw(); r.attributes("-topmost", True); v = messagebox.askyesno("Chave sem senha", t, parent=r); r.destroy(); return v
    except Exception: pass
    try: return input("\n" + t + " [s/N] ").strip().lower().startswith("s")
    except Exception: return False
if sim_nao(PERG): gravar("chave-privada.pem", chave.private_bytes(Encoding.PEM, PrivateFormat.PKCS8, NoEncryption()))
open(os.path.join(pasta, "LEIA-ME.txt"), "w", encoding="utf-8").write(
    "Certificado: %s\nTitular: %s\nVálido até: %s\n\n" % (os.path.basename(pfx), cn, fim.strftime("%d/%m/%Y")) +
    "certificado.pem = a parte pública (pode mostrar).\nchave-privada*.pem = SEGREDO. Não mande para ninguém, nem para IA, nem para o GitHub.\n"
    "chave-privada-protegida.pem usa a mesma senha do certificado.\n")
print("\n✅ Pronto. Arquivos em:", pasta)
for f in sorted(os.listdir(pasta)): print("   -", f)
print("\n⚠️ A chave privada é SEGREDO: guarde só aqui. Para usar no 🔐 Token PDPJ, escolha estes arquivos nele.")
abrir_pasta(pasta)
print("PRONTO")
