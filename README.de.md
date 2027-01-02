# Text Anchor Review — Eine leichtgewichtige Bibliothek für exakte Textabgleiche als Ergänzung zur approximativen Suche

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [MIT-Release 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [Offizielle Website](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**Approximative Suche ergänzen. Exakt prüfen. Bei Unklarheit offenlassen.**

Finden Sie relevante Kandidaten mit Ihren bestehenden Such- oder KI-Werkzeugen. Prüfen Sie vor der endgültigen Bestätigung und Speicherung den Wortlaut und die Position anhand des aufbewahrten Quelltexts, auch nach einer Dokumentrevision. Lassen Sie unklare Kandidaten unbestätigt, statt zu raten oder sie zu verwerfen.

Text Anchor Review ist eine leichtgewichtige Python-Bibliothek für diesen abschließenden Prüfschritt. Anhand des ursprünglichen und des aktuellen Text-Snapshots sowie eines unabhängig aufbewahrten vertrauenswürdigen Ausstellungsdatensatzes prüft sie Wortlaut, Position, Eindeutigkeit und Konsistenz gemäß ihrem definierten Vertrag.

- **Flexible Suche:** RapidFuzz, Pythons `difflib`, KI-Extraktion wie LangExtract oder RAG können Kandidaten finden. Diese Bibliothek ergänzt sie, statt sie zu ersetzen.
- **Bestätigen oder zurückstellen (HOLD):** Nur bei erfüllten exakten Bedingungen wird eine lokale Position bestätigt; mehrdeutige, veränderte und nicht verifizierte Kandidaten bleiben offen. HOLD ist kein Urteil über den Wahrheitsgehalt.
- **Kompakt:** Das MIT-Alpha-Wheel umfasst 11.398 Bytes, hat keine externen Laufzeitabhängigkeiten und benötigt keinen externen KI-Dienst oder API-Schlüssel. (0.1.0a4)

Mathematische Modelle und bedingte formale Verifikation stützen ausgewählte Bestätigungsregeln und Terminierungseigenschaften interner Abgleichalgorithmen. Dies ist kein vollständiger maschinengeprüfter Beweis der Python-Implementierung. Prüfen Sie den Vertrag und die Grenzen unten, um selbst über die Eignung zu entscheiden. Die genannten Suchwerkzeuge sind Beispiele, keine offiziellen Integrationen oder Empfehlungen. Der empfohlene Ablauf bewahrt die Breite der Suche und setzt exakte Prüfungen dort ein, wo sie nötig sind; frühere exakte Prüfungen sind nicht grundsätzlich ungeeignet. Semantischer Wahrheitsgehalt und Quellenauthentizität werden nicht geprüft.

## Unklarheit offenlassen und die Entscheidung weitergeben

HOLD ist ein reguläres Prüfergebnis, kein Fehler. Ungeklärte Aussagen nicht bestätigen, sondern den Grund und verfügbare Belege weitergeben. Menschen, KI oder andere Systeme können entscheiden oder zusätzliche Informationen beschaffen und erneut prüfen. Die aufrufende Anwendung steuert dies; eine automatische Ausführung oder richtige Antwort wird nicht garantiert. Bei Ressourcenlimits kann Teilergebnis-Evidenz fehlen.

Ohne exakte Positionsbestätigung den Status bewahren, keinen Offset erfinden. Abweichung, Unklarheit oder Ressourcenlimit beweisen weder Wahrheit noch Falschheit.

## Stärken und Grenzen

| Stärke | Einschränkung oder außerhalb des Umfangs |
| --- | --- |
| Wörtliche Gleichheit auf Zeichenebene | Unscharfe Suche, Schreibvarianten, Paraphrasen |
| Exakte lokale Zeichenpositionen | Semantisches Verständnis |
| Bedingte Neulokalisierung in revidierten Snapshots | Verfolgung eines Ankers mit verändertem ursprünglichem Kontext |
| Vollständige Zählung überlappender Vorkommen | Erraten des gemeinten Kandidaten |
| Vergleich von Quellenkennungen, Snapshot-Hash und vertrauenswürdigem Ausstellungsdatensatz | Authentifizierung von Quellen, Beweis einer Behauptung oder Wahrheit |

## Ablauf

1. **Suche:** Approximative Suche, KI-Extraktion oder RAG findet Kandidaten breit und flexibel.
2. **Nach der Suche:** Der Aufrufer prüft die beabsichtigte Auswahl im Original und bewahrt einen vertrauenswürdigen Ausstellungsdatensatz unabhängig auf.
3. **Endprüfung:** Vor Bestätigung und Speicherung vergleicht die Bibliothek den eingereichten Datensatz mit dem Ziel-Snapshot gemäß ihrem Vertrag.
4. **Bestätigen oder HOLD:** Nur eine qualifizierte lokale Position bestätigen; unklare, veränderte, unbekannte oder außerhalb des Budgets liegende Kandidaten für spätere Beurteilung unbestätigt lassen.

## Einsatzgebiete

- Deep Research und RAG: lokale Zitatpositionen anhand aufbewahrter Texte prüfen.
- Zitat- und Quellenmanagement: Quellenidentifikatoren und lokale Snapshot-Hashes abgleichen.
- Dokumentrevision und Datenprüfung: unveränderten, eindeutigen Kontext neu lokalisieren oder offenlassen.

Kein Fuzzy-Suchsystem, semantisches Ähnlichkeitsmodell, Faktenprüfer, Quellenauthentifizierungsdienst oder universelles Hochgeschwindigkeits-Substring-Suchsystem. Für einfache Abgleiche in einem Dokument genügt oft die Python-Standardbibliothek.

## Installation

Python 3.12 oder 3.13 erforderlich. 0.1.0a4 ist eine MIT-Alpha-Vorabversion; seit 0.1.0a3 hat sich das Laufzeitverhalten nicht geändert. Verwenden Sie das bereitgestellte Wheel oder Quellarchiv in einer isolierten Umgebung. Distributionsname: `yuji-text-anchor-review`; Import: `text_anchor_review`. Laden Sie Wheel oder vollständige Quelldistribution vom [Release 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) herunter. 

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## Beispiel: breit suchen, streng bestätigen

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

Erwartete Ausgabe:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

Der Aufrufer muss sicherstellen, dass Quellenidentität, extrahierter Klartext und Ausstellungsdatensatz geeignet und unabhängig vertrauenswürdig sind. Den vertrauenswürdigen Datensatz niemals aus einem eingereichten Kandidaten erzeugen. Die Bibliothek ruft keine URLs ab, authentifiziert keine Autoren und bietet keinen Trust Store.

## Vertrag und Grenzen

`Source` bezeichnet angeforderte und tatsächliche URL/Kennung sowie den Extraktionsbereich. `Snapshot` enthält nichtleeren, unveränderlichen Klartext und dessen lokalen SHA-256. `Session.issue(lo, hi, pad=32)` stellt einen versionierten Proof-Datensatz aus. Bereiche sind halboffene Python-Stringindizes (Unicode-Codepunkte, keine Byte- oder Graphemoffsets).

Für den unabhängigen Ausstellungsvergleich und Ressourcenlimits `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)` verwenden. `locate(proof)` prüft nur einen kanonischen lokalen Proof, nicht die unabhängig ausgestellte Auswahl von Bereich/pad oder diese Limits.

Ein unveränderter Textkörper derselben Quelle behält die ursprüngliche Auswahl. Sonst muss der exakte ursprüngliche Kontext sowohl im Original als auch im Ziel eindeutig sein und der ausgewählte Ausdruck exakt übereinstimmen. Keine Normalisierung, Leerraumkorrektur oder unscharfe Suche.

| Ergebnis | Bedeutung |
| --- | --- |
| SAME_BODY | Identischer Originaltext und Auswahl |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | Eindeutiger exakter Kontext; lokale Position bestätigt |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | Unzureichender oder mehrdeutiger Kontext |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | Ursprünglicher exakter Kontext nicht gefunden |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | Quellenidentität oder Ziel nicht verifiziert |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | Unabhängiger Ausstellungsdatensatz weicht ab oder Limits überschritten |

Vertragswidrige Typen/Bereiche können Ausnahmen auslösen. Zeichenlimits sind keine allgemeinen CPU-Zeit-/RSS-Grenzen und decken vorherige Beschaffung oder Snapshot-Erstellung nicht ab. Ausnahmen, nicht bestätigende Zustände und fehlende Eingaben sind unbestätigt, kein Gegenbeweis für eine Behauptung.

**Exakte Übereinstimmung ist keine semantische Wahrheit und kein Herkunftsnachweis.** Wurde gleicher Kontext anderswo kopiert und ändert sich der gemeinte Bezug, kann die lokale Relokalisierung dennoch gelingen. Keine Garantie für Signaturprüfung, Quellenauthentizität, Belegbarkeit einer Behauptung, Sicherheit aller Eingaben oder semantische Identität.

## Designphilosophie: Sicherheit und Terminierung unterscheiden

Die Bibliothek entstand aus der Forschung an einer eigenständig entwickelten Deep-Research-Engine zur Suche nach Musik für Playlists.

- **Sicherheit (Vermeidung falscher Bestätigungen):** Bestätigungsbedingungen definieren; sind sie nicht feststellbar, HOLD.
- **Terminierung:** Wann soll die Exploration enden? Die übergeordnete Engine nutzt natürliche Konvergenz anhand des Suchfortschritts und neuer Funde sowie mathematische Konvergenz anhand mathematisch definierter Abschlussbedingungen.

Die Stop-Regel der Engine ist ein ODER: **STOP, sobald natürliche oder mathematische Konvergenz festgestellt ist.** Eine einzelne Runde ohne neue Funde, eine nicht verfügbare Quelle oder ein einzelnes HOLD belegt allein keine Konvergenz.

**Bei Unklarheit offenlassen. Bei festgestellter Konvergenz stoppen.**

Dies ist der Entwicklungshintergrund, keine Funktion dieses Pakets. Text Anchor Review prüft lokal exakt und liefert HOLD-Zustände; es entscheidet nicht über die Konvergenz des gesamten Forschungsprozesses. Die Terminierung interner Abgleiche endlicher Texte ist davon getrennt und Gegenstand bedingter mathematischer Verifikation. Weitere unabhängige Bibliotheken werden erforscht und entwickelt.

## Formale Verifikation — gesicherter Umfang

Mathematische Modelle, maschinengeprüfte Verifikationsbedingungen und unabhängige Regressionstests stützen den exakten Abgleich. Es handelt sich um **partielle, bedingte formale Verifikation**, keinen maschinengeprüften Gesamtbeweis. Die Kernimplementierung des MIT-Releases 0.1.0a4 ist byteidentisch mit der untersuchten Implementierung.

| Bereich | Nachweis und Geltungsbereich |
| --- | --- |
| Korrektheit (Soundness), Vollständigkeit, Eindeutigkeit | Modellbedingungen für lokale Exaktheit, eindeutige Kontextrelokalisierung und sich ausschließende Bestätigung/HOLD unter dem Vertrag |
| Interne Terminierung und Vorkommenszählung | Lokale KMP-Lemmata für beliebige endliche Länge, Präfix-/Fallback-Invarianten, Fensterpartition und abstrakte Steuerung mit Z3; mathematische Induktion verbindet die Bedingungen. Bedingte Komplexitätsgrenzen, keine unbedingte Linearzeit für gemischte Suche |
| Bezug zum Python-Quellcode | Ausgewählte tatsächliche AST-abgeleitete Pfade und Schleifenübergänge, begrenzte Verfeinerung mit expliziten Annahmen zu Primitiven und gültiger Initialisierung |
| Gegenbeispiele und Regression | Absichtliche Code-Mutationen und unabhängige Sollausgaben; 4.227.552 normale Regressionen unter Python 3.12/3.13 ohne beobachtete Abweichungen. Endliche Tests beweisen nicht alle Eingaben |

Initial 117 Verpflichtungen: negierte Bedingung 92 UNSAT, 23 SAT (Erreichbarkeits-/Gegenbeispielkontrollen), 2 UNKNOWN. Für allgemeine Längen 54 lokale Verpflichtungen UNSAT und vier zusätzliche abstrakte Steuerungsbedingungen mittels beschränkter Horn-Klauseln geprüft. Ausgewählte AST-Ausgabepfade: 20 UNSAT, 40 SAT (einschließlich Erreichbarkeit und Mutationen), 1 UNKNOWN. Quellcode-Such-/Steuerungsverfeinerung: 51 UNSAT (46 nicht vakuös, fünf unerreichbare Pfade), 17 SAT (16 erkannte Mutationen, eine fehlende abstrakte Annahme). Nicht zu einer Beweisanzahl addieren. UNSAT bezeichnet die Unerfüllbarkeit der negierten Bedingung unter Modell und Annahmen; SAT und UNKNOWN sind keine Beweiserfolge. Explizite Zeugen validierten einige Annahmen. Solver und Modell bleiben Teil der Vertrauensbasis.

**Grenzen:** Gültiger unveränderlicher Text, korrekt initialisierte Source/Snapshot/Session, unabhängig aufbewahrte vertrauenswürdige Datensätze, angenommene Semantik der Python-Builtins, Unicode, Arrays, regulären Ausdrücke, Hashes und Caches sowie verfügbare endliche Ressourcen. Vollständige Implementierungs-/VM-Äquivalenz, allgemeine Korrektheit der AST-Übersetzung, unabhängige Kernelprüfung aller Beweisobjekte und unbedingte Worst-Case-Ressourcengrenzen sind nicht nachgewiesen. Keine Beweise für SHA-256-Kollisionsfreiheit, Quellenauthentizität, semantische Identität oder Wahrheit; keine Behauptung, dass konkurrierenden Bibliotheken formale Verifikation fehlt.

## Messergebnisse und Einschränkungen

MIT alpha 0.1.0a4: Wheel 11.398 Bytes (ca. 11 KB), vollständige Quelldistribution 22.413 Bytes. Keine externen Laufzeitabhängigkeiten, kein KI-Dienst oder API-Schlüssel; Vorabversion, frühere a3-Lizenz unverändert.

Frühere Regressionen unter demselben Vertrag: 4.227.552 normale Ausführungen unter CPython 3.12/3.13, keine beobachtete Abweichung (je 2.113.776, nicht 4,2 Millionen unterschiedliche reale Dokumente). Synthetische Daten, unabhängige Referenzen, manipulierte Ausstellungsdatensätze und Gegenbeispiele. Die Verifikation setzt explizite Annahmen voraus; keine universellen Beweise der Implementierung und Primitive.

Synthetischer Wiederholungstest: 65.536 wiederholte Zeichen, 64.513 überlappende Zielvorkommen; **vollständige Zählung**, gleiche vollständige Ausgabe gegenüber einfacher überlappender `str.find`-Schleife:

| Umgebung | Bibliothek / Standardbibliothek, Median |
| --- | --- |
| Python 3.12 (früher) | 16,90 / 217,69 ms |
| Python 3.13 (früher) | 15,93 / 165,82 ms |
| MIT a4 Python 3.12.16 | 16,42 / 206,49 ms (12,57x) |
| MIT a4 Python 3.13.5 | 14,44 / 147,75 ms (10,23x) |

a4: vorgefertigte Snapshots, fünf alternierende Batches à drei Abfragen. Saubere Installation des extern heruntergeladenen Releases bestand pro Interpreter 40/40 Tests. Leistungsaussage nur für diesen dichten Vollausgabe-Fall, keine garantierten Raten. Wenn nur Status und Position nötig sind, kann einfaches Python schneller sein. Keine Behauptung von Neuheit, universeller Geschwindigkeitsüberlegenheit oder Marktakzeptanz. Reproduktionsskript `benchmarks/compare_full.py` in der Quelldistribution: nach Installation ausführen, berichtet Messzeit/Gleichvertragsprüfung/Python-Version/Größe; Ergebnisse variieren. Privater Forschungskorpus wird nicht verteilt.

## Optional: Kombination mit LangExtract (unabhängiges Beispiel)

[LangExtract](https://github.com/google/langextract) identifiziert Extraktionskandidaten und ordnet sie dem Quelltext zu. Selbst ohne unscharfe/partielle Übereinstimmung können sich Token- und Zeichenübereinstimmung unterscheiden (Groß-/Kleinschreibung, Leerraum). Das ist ein Vertragsunterschied, kein Fehler in LangExtract.

Für ein Dokument reichen oft Bereichsprüfung und Python-Slice-Vergleich. Für revidierte Dokumente und unabhängig gespeicherte Ausstellungsdatensätze stellt dieses Paket eine zusätzliche exakte Prüfstufe bereit. Kandidaten sind keine vertrauenswürdigen Belege: Grenzen, Text und beabsichtigte Auswahl zuerst prüfen, dann Datensatz unabhängig aufbewahren. Mehrfachvorkommen ohne autoritative Auswahl bleiben unbestätigt.

Die Quelldistribution enthält `examples/langextract_example.py`, mit tatsächlichem Resolver von LangExtract 1.7.3 und fester JSON-Ausgabe (kein LLM-Aufruf). Separat `python -m pip install langextract==1.7.3`, Wheel installieren, Quelldistribution entpacken, im Wurzelordner `python examples/langextract_example.py` ausführen. Keine Laufzeitabhängigkeit. Ausgabe:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

Kontrollierter Python-3.12.16-Test: separates Kandidatengate stimmt pro Resolver-Policy (zwei) mit unabhängigem Slice-Orakel in 212/212 synthetischen Fällen überein (65 eindeutige Positionen bestätigt, 139 HOLD, acht nicht aus Kandidatenausgabe wiederhergestellt); keine 212 akzeptierten Extraktionen. Von 150 Revisionen vier vor Ausstellung zurückgestellt; in den übrigen 146/146 Fällen stimmen sowohl Bibliothek als auch Standard-Python-Vollvertragsimplementierung mit Orakel überein (71 bestätigt, 75 unbestätigt). Acht absichtliche ungültige Bereichs-/Textmutationen abgelehnt. Öffentliche `lx.extract`-API mit lokalem Modell und fester Ausgabe geprüft. Reale LLM-Genauigkeit und unabhängige Produktionsadoption nicht nachgewiesen. Reines Python kann den Vertrag ersetzen; der Vorteil ist eine kleine getestete Schnittstelle.

Inoffizielles, unabhängig getestetes Beispiel, keine offizielle Integration, Partnerschaft oder Empfehlung durch Google. LangExtract hat eine eigene [Apache-2.0-Lizenz](https://github.com/google/langextract/blob/main/LICENSE); sein Code wird nicht weiterverteilt, seine Lizenz nicht verändert.

## Lizenz und Feedback

Seit **0.1.0a4** unter [MIT-Lizenz](https://opensource.org/license/mit) (SPDX: MIT): kommerzielle und nichtkommerzielle Nutzung, Änderungen, Weitergabe, Unterlizenzierung und Verkauf unter den Bedingungen einschließlich Erhalt der Urheberrechts-/Erlaubnisvermerke. Siehe LICENSE und NOTICE. Nur veröffentlichte Software und Dokumentation, keine anderen Projekte/Assets. 0.1.0a3 bleibt unter PolyForm Noncommercial 1.0.0; für MIT-Distribution 0.1.0a4 verwenden.

Projektausrichtung und Veröffentlichung: Yuji Library Project, mit KI-Unterstützung entwickelt und validiert. Keine Drittanbieterempfehlung oder Zugehörigkeit. Fehlerberichte mit minimalem synthetischem Beispiel, Python-Version, erwartetem/tatsächlichem Zustand und Reproduktionsschritten. Keine vertraulichen Dokumente, Zugangsdaten oder personenbezogenen Informationen.

**Yuji Library Project**

*Leichtgewichtig. Exakt. Zum Ergänzen, nicht zum Ersetzen.*
