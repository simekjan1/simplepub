NÁVOD K OBSLUZE: Váš CMS pro rychlý web:

Tento systém (`cms.py`) je váš osobní motor pro web. Vezme vaše texty, oblékne je do krásného kabátu a pošle je na internet. Žádné složité nastavování, prostě píšete a publikujete.

1. První spuštění: Soubor `nastaveni.txt`
Než skript poprvé pustíte, musíte mu říct, kdo jste a kam má články posílat. Vytvořte u skriptu soubor `nastaveni.txt` a naplňte ho takto:

cesta_git:** Cesta k vaší lokální složce s GitHub repozitářem.
autor:** Vaše jméno (objeví se v článcích).
nazev_webu:** Jméno vašeho projektu.
ga_kod:** (Volitelné) Váš kód pro Google Analytics.

2. Struktura složek (ve složce `data`)
`1._txt_do_html/1._vstup`**: Tady začíná kouzlo. Sem vložte své hotové články v `.txt`.
`1._txt_do_html/2._vystup`**: Tady najdete hotové webové stránky připravené k prohlížení.
`2._html_do_txt`**: Slouží pro zpětnou úpravu. Když vložíte HTML do vstupu, skript vám z něj vyrobí znovu textový soubor.
`3_věci_pro_skript`**: Zde musí být `template.html` (vzhled článku) a váš `index.html` (hlavní stránka).

## 3. Jak psát články (Pravidla hry)
Aby článek vypadal skvěle, používejte tyto značky:

1.  **Hlavička (Povinná):** Každý článek musí začínat takto:
    ---
    shrnutí: Zde napište krátký popis, o čem článek je.
    ---

2.  Nadpisy:** Používejte # pro hlavní nadpis a ## pro podnadpisy.
3.  Citace:** Pokud chcete zvýraznit důležitou myšlenku (velká červená citace), dejte na začátek řádku znak >.
4. Vychytávky:** Na začátek řádku můžete dát emoji 👉, ✅, ❌, 🔹, ⚠️, skript z nich udělá pěkné odrážky.

## 4. Funkce menu
1.  **PŘEVÉST TXT -> HTML**: Vyrobí z vašich textů webové stránky.
2.  **PŘEVÉST HTML -> TXT**: Rozebere webovou stránku zpět na text, abyste ji mohli snadno upravit.
3.  **PUBLIKOVAT NA GITHUB**: Vezme vše hotové, nahraje to na internet a aktualizuje váš web. (Vyžaduje nainstalovaný Git).

5. Jak si upravit vzhled
Nejste spokojeni s modrou barvou nebo písmem? Všechno ovládáte v souboru `data/3_věci_pro_skript/template.html`.

Barvy:** Najděte v horní části sekci `:root`. Tam můžete změnit `--bg-dark` (barva pozadí) nebo `--accent-blue` (barva prvků). Stačí tam vložit jiný kód barvy (např. `#1a1a1a`).
Písmo:** Skript používá moderní Tailwind CSS. Pokud chcete změnit velikost textu, hledejte v kódu třídy jako `text-lg` (velký) nebo `text-slate-100` (barva textu).
Vlastní úpravy:** Můžete měnit cokoliv mezi tagy `<style>`. Pokud chcete například jiné uvozovky u citací, upravte sekci `blockquote`.

Tip pro odvážné:** Pokud chcete úplně jiný design, můžete do `template.html` vložit jakékoliv vlastní HTML. Jen nezapomeňte zachovat značky v kudrnatých závorkách jako `{{CONTENT}}` nebo `{{TITLE}}`, jinak skript nebude vědět, kam má text vložit!

