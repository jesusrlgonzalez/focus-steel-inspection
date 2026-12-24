# Focus: Welche Teile muss ein Mensch prüfen?

*[English](README.md) · [Español](README.es.md) · Deutsch*

**[Ausprobieren](https://huggingface.co/spaces/JesusRLGonzalez/steel-plates-quality-mlops)** (Spanisch) | **[Projektseite](https://jesusrlgonzalez.github.io/focus-steel-inspection/)** (Englisch)

**Die Frage.** Ein automatisches System bestimmt den Fehlertyp jeder Stahlplatte und irrt sich manchmal. Alle Platten zu prüfen ist zu teuer. Welche soll sich ein Mensch ansehen?

**Die Antwort: zuerst die, bei denen das System am meisten zweifelt.** Bei 1.941 **echten** Platten findet man mit 1.027 geprüften Platten (53 %) neun von zehn Irrtümern. Bei zufälliger Auswahl wären 1.747 nötig. Alle Platten hatten bereits einen Fehler: Das System bestimmt den Typ, nicht ob das Teil gut ist.

**Woher das kommt.** In meiner dualen Ausbildung in Deutschland, im Metallbereich, habe ich gelernt, meine eigene Arbeit zu prüfen und Bescheid zu geben, wenn eine Korrektur nicht mehr meine Aufgabe war. Dasselbe verlange ich hier vom System.

**Was ich nicht verspreche.** Null Fehler. In der geprüften Stichprobe fällt die Kurve nach 1.398 Platten auf null. Tatsächlich blieben 7 Irrtümer, die die Stichprobe nicht gesehen hat.

**Wann man aufhört.** Am Anfang findet man alle zwei Platten einen Irrtum, zwischen 1.401 und 1.600 nur noch alle 67. Weiterprüfen lohnt sich, solange das Finden eines Irrtums weniger kostet, als ihn durchzulassen.

**Kontakt:** [Produkte und Dienstleistungen](https://jesusrlgonzalez.github.io/landing/productos/) (Spanisch)
