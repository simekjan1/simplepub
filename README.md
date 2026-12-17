# 🚀 Minimalist Python CMS (v2.1)

**Publikujte svůj web přímo z textových souborů. Rychle, přístupně a bez balastu.**

Tento systém vznikl pro lidi, kteří chtějí psát a sdílet své myšlenky, ale nechtějí se prokousávat složitým nastavením WordPressu nebo jiných těžkopádných systémů. Původně byl vyvinut s důrazem na **maximální přístupnost** pro lidi se zrakovým postižením, ale jeho jednoduchost si zamiluje každý.

## ✨ Hlavní výhody
* **Žádná databáze:** Vše běží na čistých HTML a TXT souborech.
* **Píšete v textu:** Skript automaticky převádí váš text (se značkami podobnými Markdownu) do moderního HTML.
* **Blesková rychlost:** Žádné skripty na pozadí, jen čistý kód a Tailwind CSS.
* **Přístupnost:** Generovaný kód je sémantický a plně optimalizovaný pro čtečky obrazovky.
* **GitHub Ready:** Skript obsahuje funkci pro automatické odeslání změn přímo do vašeho repozitáře.

## 🛠️ Jak začít?

### 1. Příprava prostředí
Budete potřebovat nainstalovaný **Python 3** a (volitelně pro publikování) **Git**.

### 2. Instalace
1.  Stáhněte si tento repozitář (nebo ho "forkněte").
2.  V hlavní složce vytvořte soubor `nastaveni.txt`.
3.  Do souboru vložte své údaje (vzor):
    ```text
    cesta_git: C:/Web/MujProjekt
    autor: Jan Novák
    nazev_webu: Můj Nový Web
    ga_kod: G-XXXXXXXXXX
    ```

### 3. Psaní prvního článku
Vložte soubor `.txt` do složky `data/1._txt_do_html/1._vstup`. Každý soubor musí začínat hlavičkou:
---
shrnutí: O čem je tento článek?
---
# Nadpis článku
Tady začíná váš text...

### 4. Generování a publikování
Spusťte skript:
cms.py
V menu vyberte volbu **1** (převod na HTML) a poté volbu **3** (publikovat na GitHub).

## 🎨 Vlastní vzhled
Vzhled článků můžete kompletně změnit v souboru `data/3_věci_pro_skript/template.html`. Skript do šablony automaticky doplňuje tyto značky:
* `{{TITLE}}` – Titulek článku
* `{{CONTENT}}` – Samotný text
* `{{DESCRIPTION}}` – Shrnutí pro SEO a modrý box
* `{{SITE_NAME}}` – Název vašeho webu z nastavení

## ⌨️ Když půjdete do cms/data/03._věci_pro_skript, tak je tam vedle template.html i index.html. Když ho otevřete, tak tam není nic. Web, nebo taktéž hlavní stránku, si musíte vytvořit vy. Buď sami, nebo s nějakým web masterem. Nebo můžete využít AI, umělou inteligenci, kterou mohu osobně doporučit. Díky AI mohou vznikat mé projekty. S hlavní stránkou vám už skript nepomůže. To si musíte udělat sami. 

## 🌐 Publikace článků. 
Pokud vydáte nový článek, tak ho musíte přidat na tu úvodní stránku. Skript sám o sobě neumí aktualizovat obsah index.html. Před každou publikací přidejte odkaz na článek. Pak už se skript postará o zbytek. Přidá článek na github, aktualizuje index.html, a commitne změny. 

## 👨‍💻 Autor
Tento projekt vytvořil **Jan Šimek**.
> *"Svět nevidomých není černobílý. Chtěl jsem vytvořit nástroj, který umožní komukoliv publikovat čistý a přístupný obsah bez bariér."*

"Není to nejlepší CMS na světě. Je to to nejjednodušší CMS na světě."

## ⚖️ Licence
Tento projekt je šířen pod licencí **MIT** – můžete ho volně používat, upravovat i 	sdílet.
