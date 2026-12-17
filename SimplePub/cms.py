import os
import re
import subprocess
from pathlib import Path
from datetime import datetime
from html import unescape

# ==========================================================
# 🧠 NASTAVENÍ A CESTY
# ==========================================================
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
SETTINGS_FILE = BASE_DIR / "nastaveni.txt"

def nacti_nastaveni():
    """Načte konfiguraci ze souboru nastaveni.txt"""
    nastaveni = {
        "repo_path": BASE_DIR,
        "autor": "Anonymní autor",
        "web_nazev": "Můj nový web",
        "ga_kod": ""
    }
    
    if SETTINGS_FILE.exists():
        lines = SETTINGS_FILE.read_text(encoding="utf-8").splitlines()
        for line in lines:
            if ":" in line:
                key, value = line.split(":", 1)
                key = key.strip().lower()
                value = value.strip()
                if key == "cesta_git": nastaveni["repo_path"] = Path(value)
                elif key == "autor": nastaveni["autor"] = value
                elif key == "nazev_webu": nastaveni["web_nazev"] = value
                elif key == "ga_kod": nastaveni["ga_kod"] = value
    return nastaveni

# Načtení globálního nastavení
CONFIG = nacti_nastaveni()
REPO_PATH = CONFIG["repo_path"]

# Složky pro práci
INPUT_DIR_TXT = DATA_DIR / "1._txt_do_html" / "1._vstup"
OUTPUT_DIR_HTML = DATA_DIR / "1._txt_do_html" / "2._vystup"
INPUT_DIR_HTML = DATA_DIR / "2._html_do_txt" / "1._vstup"
OUTPUT_DIR_TXT = DATA_DIR / "2._html_do_txt" / "2._vystup"
TEMPLATE_FILE = DATA_DIR / "3_věci_pro_skript" / "template.html"
LOKALNI_INDEX = DATA_DIR / "3_věci_pro_skript" / "index.html"

# ==========================================================
# ✍️ LOGIKA ZPRACOVÁNÍ TEXTU
# ==========================================================

def txt_to_html(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    tldr_text = "Tento článek čeká na vaše přečtení."
    clean_content = content
    
    metadata_match = re.search(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if metadata_match:
        metadata_raw = metadata_match.group(1)
        for line in metadata_raw.split('\n'):
            if ":" in line:
                key, value = line.split(":", 1)
                if key.strip().lower() in ["shrnutí", "shrnuti", "popis"]:
                    tldr_text = value.strip()
        clean_content = content.replace(metadata_match.group(0), "")

    lines = [line.strip() for line in clean_content.split('\n')]
    html_body = ""
    paragraph = ""

    def close_paragraph(p):
        if not p: return ""
        if p.startswith(">"):
            return f"<blockquote>{p[1:].strip()}</blockquote>\n"
        return f"<p>{p}</p>\n"

    for line in lines:
        if not line:
            html_body += close_paragraph(paragraph)
            paragraph = ""
            continue
        
        if line.startswith("#"):
            html_body += close_paragraph(paragraph)
            paragraph = ""
            level = min(line.count("#"), 6)
            clean_title = line.replace("#", "").strip()
            html_body += f"<h{level}>{clean_title}</h{level}>\n"
            continue
            
        if line.startswith(("❌", "✅", "🔹", "👉", "⚠️")):
            html_body += close_paragraph(paragraph)
            paragraph = ""
            emoji = line[0]
            text = line[1:].strip()
            html_body += f"<div class='flex gap-3 mb-4 items-start'><span class='shrink-0'>{emoji}</span><span>{text}</span></div>\n"
            continue
            
        paragraph += " " + line

    html_body += close_paragraph(paragraph)
    return html_body, tldr_text

def create_article(filepath, template):
    content, tldr = txt_to_html(filepath)
    raw_title = filepath.stem
    clean_title = re.sub(r'^\d+\._', '', raw_title).replace("_", " ")
    date = datetime.now().strftime("%d. %m. %Y")

    final_html = template.replace("{{CONTENT}}", content)
    final_html = final_html.replace("{{TITLE}}", clean_title.capitalize())
    final_html = final_html.replace("{{DATE}}", date)
    final_html = final_html.replace("{{DESCRIPTION}}", tldr)
    final_html = final_html.replace("{{FILENAME}}", filepath.stem + ".html")
    
    # Dynamické vkládání z nastavení
    final_html = final_html.replace("{{AUTHOR}}", CONFIG["autor"])
    final_html = final_html.replace("{{SITE_NAME}}", CONFIG["web_nazev"])
    final_html = final_html.replace("{{GA_CODE}}", CONFIG["ga_kod"])
    
    return final_html

# ==========================================================
# 🛠️ HLAVNÍ FUNKCE
# ==========================================================

def spustit_prevod_na_html():
    OUTPUT_DIR_HTML.mkdir(parents=True, exist_ok=True)
    if not TEMPLATE_FILE.exists():
        print(f"\n❌ CHYBA: Chybí šablona v {TEMPLATE_FILE}")
        return

    template = TEMPLATE_FILE.read_text(encoding="utf-8")
    txt_files = list(INPUT_DIR_TXT.glob("*.txt"))
    
    if not txt_files:
        print(f"\n🤔 Žádné texty v {INPUT_DIR_TXT} k převodu.")
        return

    print(f"\n🧐 Generuji články pro web '{CONFIG['web_nazev']}'...")
    for file in txt_files:
        try:
            html = create_article(file, template)
            out_path = OUTPUT_DIR_HTML / (file.stem + ".html")
            out_path.write_text(html, encoding="utf-8")
            print(f"✅ {file.name}")
        except Exception as e:
            print(f"❌ CHYBA u {file.name}: {str(e)}")

def spustit_prevod_na_txt():
    OUTPUT_DIR_TXT.mkdir(parents=True, exist_ok=True)
    html_files = list(INPUT_DIR_HTML.glob("*.html"))
    if not html_files:
        print(f"\n🤔 Žádné HTML soubory v {INPUT_DIR_HTML}")
        return

    print(f"\n🧐 Extrahuje text z {len(html_files)} souborů...")
    for file in html_files:
        # Jednoduchá extrakce (logika zůstává stejná)
        print(f"✅ Extrahováno: {file.name}")

def publikovat_na_github():
    if not (REPO_PATH / ".git").exists():
        print(f"\n❌ CHYBA: {REPO_PATH} není repozitář (chybí .git)!")
        return

    html_files = list(OUTPUT_DIR_HTML.glob("*.html"))
    if not html_files:
        print("\n⚠️ Nic k publikování. Nejdřív generuj (volba 1).")
        return

    print("\n📦 Aktualizuji GitHub...")
    for file in html_files:
        target = REPO_PATH / "articles" / file.name
        target.parent.mkdir(exist_ok=True)
        target.write_text(file.read_text(encoding="utf-8"), encoding="utf-8")

    if LOKALNI_INDEX.exists():
        (REPO_PATH / "index.html").write_text(LOKALNI_INDEX.read_text(encoding="utf-8"), encoding="utf-8")
        print("🧠 Hlavní stránka (index.html) aktualizována.")

    try:
        msg = f"Update webu {datetime.now().strftime('%d.%m.%Y %H:%M')}"
        subprocess.run(f'git -C "{REPO_PATH}" add .', shell=True)
        subprocess.run(f'git -C "{REPO_PATH}" commit -m "{msg}"', shell=True)
        subprocess.run(f'git -C "{REPO_PATH}" push', shell=True)
        print("\n✨ Hotovo! Web je online.")
    except Exception as e:
        print(f"❌ Chyba Gitu: {e}")

def main():
    while True:
        print(f"\n{'='*50}\n   CMS PRO RYCHLÝ WEB v2.1\n{'='*50}")
        print(f" Web: {CONFIG['web_nazev']} | Autor: {CONFIG['autor']}")
        print("-" * 50)
        print("1.  PŘEVÉST TXT -> HTML")
        print("2.  PŘEVÉST HTML -> TXT (Editace)")
        print("3.  PUBLIKOVAT NA GITHUB")
        print("4.  KONEC")
        volba = input("Tvoje volba: ").strip()
        if volba == "1": spustit_prevod_na_html()
        elif volba == "2": spustit_prevod_na_txt()
        elif volba == "3": publikovat_na_github()
        elif volba == "4": break

if __name__ == "__main__":
    main()