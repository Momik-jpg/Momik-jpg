<picture>
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/profile-header-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/profile-header-mobile.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-header-workspace-hq.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile-header-workspace-light.png">
  <img alt="Andrin Maag – IMS-Schüler mit Fokus auf C#, Kotlin, Android und Python" src="assets/profile-header-workspace-light.png">
</picture>

# Hallo, ich bin Andrin. 🌱

Ich bin IMS-Schüler aus dem Aargau. Ich entwickle Android-Apps, Windows-Werkzeuge und Spiele – besonders gerne Software, die ein konkretes Problem im Alltag löst.

**Ich suche ein IMS-Praktikum in der Applikationsentwicklung ab August 2027 in der Schweiz.**

**Mein Fokus:** Kotlin und Android · C# und .NET · Python für Datenanalyse

[Projekte ansehen](#user-content-projekte) · [Alle Repositories](https://github.com/Momik-jpg?tab=repositories)

<a name="projekte"></a>

## Ausgewählte Projekte ✨

| Lust auf … | Projekt | Einstieg |
| --- | --- | --- |
| 📚 Schulalltag organisieren | Prüfungs-Countdown · Android | [Beta 15](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15) |
| 🧰 Lokale Konten verwalten | Codex Simple Accounts · Windows | [Unsignierte Windows-Version 1.6.0](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0) |
| 🛰️ Ein kleines Arcade-Spiel | Orbit Defender · .NET | [Spielmenü ansehen](https://github.com/Momik-jpg/orbit-defender-monogame/blob/60e8151acadd0e874e4e42cec2b66c5e495006f8/docs/orbit-defender-menu-small.png) |
| 🌍 Daten und Modelle erkunden | CO₂-Datenanalyse · Python | [Modellvergleich ansehen](https://github.com/Momik-jpg/LB259/blob/5a3d0439e24c8125a74b9f072fda56aaa61aaa06/plots/country-holdout-sensitivity.svg) |
| 🏘️ Baugesuche prüfen | Heimatschutz-Prototyp · Node.js | [Quellen und Arbeitsliste](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB#readme) |

<sub>Von der kleinen Idee bis zum überprüfbaren Ergebnis 🌱</sub>

### 📚 [Prüfungs-Countdown](https://github.com/Momik-jpg/TestColdown)
**Schulalltag organisieren · Kotlin / Android**

Eine Android-App für Prüfungen, Stundenplan und Erinnerungen. Dazu kommen Widgets, Notenberechnung und iCal-Synchronisation.

**Technischer Schwerpunkt:** zeitabhängige Abläufe, Delta-Sync und lokal verschlüsselte iCal-Links.

**Geprüft:** Im [Android-14-Emulatortest](https://github.com/Momik-jpg/TestColdown/actions/runs/47631259131) liess sich eine fiktive Prüfung offline speichern, bei 200 % Schrift im Querformat bearbeiten und nach dem Neustart wiederfinden. Geprüft wurde der integrierte Prüfstand, nicht das veröffentlichte Beta-APK.

[Code & Einrichtung](https://github.com/Momik-jpg/TestColdown#readme) · [Android-Beta 15](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15)

### 🧰 [Codex Simple Accounts](https://github.com/Momik-jpg/Codex-Simple-Accounts)
**Lokale Windows-Werkzeuge · C# / .NET**

Eine unabhängige Windows-App zum Verwalten und Wechseln lokaler Codex-Konten, mit Tray-Menü und Aufgabenrouter für die Modell- und Denkstufenwahl.

**Technischer Schwerpunkt:** DPAPI-Verschlüsselung, atomarer Austausch der Anmeldung und ein abbrechbarer Wechselablauf.

[Code & Einrichtung](https://github.com/Momik-jpg/Codex-Simple-Accounts#readme) · [Windows-Version 1.6.0 mit Prüfsumme (unsigniert)](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0) · [Wiederherstellung bei fehlerhaften Einstellungen](https://github.com/Momik-jpg/Codex-Simple-Accounts/pull/4)

### 🛰️ [Orbit Defender](https://github.com/Momik-jpg/orbit-defender-monogame)
**Interaktive Spielmechanik · C# / MonoGame**

Ein Arcade-Spiel mit Gegnern, Kollisionen, steigender Schwierigkeit und persistenten Highscores.

**Mein Beitrag:** Beschädigte oder nicht lesbare Highscore-Dateien werden nicht überschrieben. [Regressionstests](https://github.com/Momik-jpg/orbit-defender-monogame/pull/3) prüfen, dass die Originaldatei erhalten bleibt und nach der Reparatur neue Scores gespeichert werden können. [16 Tests im Merge-Build](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/38769822549/job/116542392514).

**Bedienung im kleinen Fenster:** Im [automatischen Linux-Fenstertest](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/47751834950) bleiben die Steuerung und alle zehn Demo-Ranglistenplätze auch bei 480 × 640 Pixeln sichtbar.

[Gerendertes Spielmenü (Demo-Werte)](https://github.com/Momik-jpg/orbit-defender-monogame/blob/60e8151acadd0e874e4e42cec2b66c5e495006f8/docs/orbit-defender-menu-small.png) · [Code, Steuerung & lokaler Start](https://github.com/Momik-jpg/orbit-defender-monogame#readme)

### 🌍 [CO₂-Datenanalyse](https://github.com/Momik-jpg/LB259)
**Modelle kritisch auswerten · Python / scikit-learn / Jupyter**

Ein Schulprojekt mit öffentlichen Daten von Our World in Data. Ich vergleiche lineare Regression und Entscheidungsbäume und prüfe die Modelle auf getrennten Ländergruppen.

**Mein Beitrag:** Datenbereinigung, explorative Analyse, Modellvergleich und strengere Ländergruppen-Validierung.

**Grenze:** Das Demo-Sample mit 1'000 Zeilen ist nicht repräsentativ; die Ergebnisse sind keine belastbare globale Emissionsprognose.

[Grafik: Modell und Median vergleichen](https://github.com/Momik-jpg/LB259/blob/5a3d0439e24c8125a74b9f072fda56aaa61aaa06/plots/country-holdout-sensitivity.svg) · [Validierung nachrechnen (PR)](https://github.com/Momik-jpg/LB259/pull/3) · [Notebooks](https://github.com/Momik-jpg/LB259#readme)

### 🏘️ [Baugesuche für den Heimatschutz Aargau](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB)
**Quellen nachvollziehbar auswerten · JavaScript / Node.js / SQLite**

Ein Teamprototyp, der kommunale Baugesuche für die manuelle Prüfung vorsortiert. Im gemeinsamen Prüfstand bleiben Publikationsdatum und Frist unterscheidbar, und begonnene Notizen bleiben beim richtigen Gesuch.

[Code & Projektbeschreibung](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB#readme) · [Gemeinsamer Prüflauf mit Beispieldaten](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/actions/runs/47651319930) · [Lokale Demo (Entwurf)](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/pull/28)

## Gemeinsam besser bauen 🌿

Ich arbeite auch an bestehenden Open-Source-Projekten mit:

- **[DevView · Kotlin / OpenAPI](https://github.com/worldline/devview/pull/131):** Im Review habe ich fehlerhafte OpenAPI-Referenzen und einen Fehler bei verschachtelten Referenzen zwischen Dateien gefunden. Vor dem Merge ergänzte der Maintainer [die Prüfung der Referenzpfade](https://github.com/worldline/devview/commit/ead88d9b31a684622a212b2e668c3602141480f1) und [die relative Auflösung verschachtelter Referenzen](https://github.com/worldline/devview/commit/fa78338cdffe3cadf2dd8cdefb06a241bae7d0b2), jeweils mit Regressionstests.
- **[UMR · Java / Forge](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod):** gemeinsames Minecraft-Mod-Projekt mit Aleksandar Nikolic. Ich habe die Client-Registrierung vom gemeinsamen Mod-Einstieg getrennt und die Grenze mit [Regressionstests](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod/pull/3) abgesichert.

Kleine Beiträge zählen für mich, wenn sie das Projekt verständlicher, zuverlässiger oder leichter wartbar machen.

## Wie ich arbeite

- **Verstehen:** Was brauchen die Nutzer, und welche Einschränkungen gibt es?
- **Umsetzen:** Funktionen in überschaubare Komponenten aufteilen.
- **Prüfen:** Randfälle, Fehlerbehandlung und Bedienung kontrollieren.
- **Dokumentieren:** Einrichtung, Entscheidungen und bekannte Grenzen erklären.

Aktuell vertiefe ich automatisierte Tests, wartbare Architektur und die Qualität von Releases.

---

<details>
<summary><strong>English · About me and my projects</strong></summary>

## Hi, I'm Andrin.

I'm an IMS student from Aargau, Switzerland. I build Android apps, Windows utilities and games, with a focus on software that solves practical problems.

**I'm looking for an IMS application development internship in Switzerland starting August 2027.**

**Focus:** Kotlin and Android · C# and .NET · Python for data analysis

### Selected projects

- **[Exam Countdown](https://github.com/Momik-jpg/TestColdown):** an Android app for exams, schedules, reminders, widgets and iCal synchronisation. Technical focus: time-based behaviour, delta sync and encrypted local calendar URLs. [Android beta 15](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15).
- **[Codex Simple Accounts](https://github.com/Momik-jpg/Codex-Simple-Accounts):** an independent Windows utility for managing local Codex accounts, with a tray menu and task routing for model and reasoning effort selection. Technical focus: DPAPI encryption, atomic authentication replacement and a cancellable switching flow. [Unsigned Windows version 1.6.0 and checksum](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0).
- **[Orbit Defender](https://github.com/Momik-jpg/orbit-defender-monogame):** a C# / MonoGame arcade game. I added [a fix and regression tests](https://github.com/Momik-jpg/orbit-defender-monogame/pull/3) that keep damaged or unreadable high-score data intact. [Rendered menu preview with sample scores](https://github.com/Momik-jpg/orbit-defender-monogame/blob/60e8151acadd0e874e4e42cec2b66c5e495006f8/docs/orbit-defender-menu-small.png).
- **[CO₂ Data Analysis](https://github.com/Momik-jpg/LB259):** a Python school project using Our World in Data. My contribution includes data cleaning, exploratory analysis, model comparison and validation on separate country groups. The 1,000-row demo sample is not representative and does not support reliable global emissions forecasts. [See the holdout comparison](https://github.com/Momik-jpg/LB259/blob/5a3d0439e24c8125a74b9f072fda56aaa61aaa06/plots/country-holdout-sensitivity.svg).

- **[Heimatschutz Aargau prototype](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB):** a Node.js/SQLite team project for preparing municipal building applications for manual review. The [combined review run](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/actions/runs/47651319930) uses sample data to verify that dates stay distinguishable and draft notes follow the right case. [Local demo instructions (draft)](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/pull/28).

### Open-source participation

- **[DevView · Kotlin / OpenAPI](https://github.com/worldline/devview/pull/131):** I found two reference-resolution defects in review. The maintainer added [validation of reference paths](https://github.com/worldline/devview/commit/ead88d9b31a684622a212b2e668c3602141480f1) and [resolution relative to the containing document](https://github.com/worldline/devview/commit/fa78338cdffe3cadf2dd8cdefb06a241bae7d0b2), with regression tests, before merging.
- **[UMR · Java / Forge](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod/pull/3):** a Minecraft mod built with Aleksandar Nikolic. I separated client-only registration from the common entry point and added regression tests.

### How I work

Understand the user's problem, build manageable components, check edge cases and document setup and limitations.

I'm currently improving automated testing, maintainable architecture and release quality.

</details>
