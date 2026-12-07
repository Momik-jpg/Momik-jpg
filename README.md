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

Einblicke ohne Installation:

- [Prüfungs-Countdown: App-Ansichten](https://testcoldown-work-30min.andrin875272.chatgpt.site/#ansichten)
- [Codex Simple Accounts: Windows-Tests und Quellstand](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/47793281072)
- [Orbit Defender: Spielszene](https://github.com/Momik-jpg/orbit-defender-monogame/blob/345fae53770c675ed56af5187ca3e5a0aba035e2/docs/orbit-defender-gameplay.png) · [Rangliste mit Beispielnamen](assets/orbit-defender-menu-qa.png)
- [CO₂-Analyse: Modellvergleich](https://github.com/Momik-jpg/LB259/blob/b501c84781c5c834b4f387af0b577fa45925ad5a/plots/country-holdout-sensitivity.svg)
- [Heimatschutz Aargau: Arbeitsliste mit fiktiven Baugesuchen](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/blob/f5cb24966557103a3ea914a1ca9586a42937fdb6/docs/arbeitsliste-vorschau.md)

<sub>Von der kleinen Idee bis zum überprüfbaren Ergebnis 🌱</sub>

### 📚 [Prüfungs-Countdown](https://github.com/Momik-jpg/TestColdown)
**Schulalltag organisieren · Kotlin / Android**

Eine Android-App für Prüfungen, Stundenplan und Erinnerungen. Dazu kommen Widgets, Notenberechnung und iCal-Synchronisation.

**Technischer Schwerpunkt:** zeitabhängige Abläufe, Delta-Sync und lokal verschlüsselte iCal-Links.

**Geprüft:** Im [Android-14-Emulator](https://github.com/Momik-jpg/TestColdown/actions/runs/47631259131/job/146025156579) wurden eine fiktive Prüfung bei 200 % Schrift im Querformat und der verschlüsselte Backup-Export samt Wiederherstellung nach Neustart geprüft. Das ist ein Testbuild, nicht das Beta-APK. Ein separater [gemeinsamer Prüfstand](https://github.com/Momik-jpg/TestColdown/tree/cccf4279bb0a5c5bf93a6652efc295c8e5b29c5f) verbindet Kalenderimport, Konfliktanzeige und Agenda-Wechsel um Zürcher Mitternacht. 209 automatisierte Tests liefen lokal.

[App-Ansichten ohne Installation](https://testcoldown-work-30min.andrin875272.chatgpt.site/#ansichten) · [Code & Einrichtung](https://github.com/Momik-jpg/TestColdown#readme) · [Android-Beta 15: Download, Prüfsumme und Update-Hinweis](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15)

### 🧰 [Codex Simple Accounts](https://github.com/Momik-jpg/Codex-Simple-Accounts)
**Lokale Windows-Werkzeuge · C# / .NET**

Eine unabhängige Windows-App zum Verwalten und Wechseln lokaler Codex-Konten, mit Tray-Menü und Aufgabenrouter für die Modell- und Denkstufenwahl.

**Technischer Schwerpunkt:** DPAPI-Verschlüsselung, atomarer Austausch der Anmeldung und ein abbrechbarer Wechselablauf.

[Code & Einrichtung](https://github.com/Momik-jpg/Codex-Simple-Accounts#readme) · [Test-Installer v1.6.0 (unsigniert) und Prüfsummen](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0) · [Wiederherstellung bei fehlerhaften Einstellungen](https://github.com/Momik-jpg/Codex-Simple-Accounts/pull/4).

**Prüfnachweis:** [145 Windows- und 57 Offline-Tests](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/47620746260/job/145991027007) im kombinierten Review-Stand, einschliesslich aktueller Screenreader-Beschriftungen nach Namensänderungen. Nicht derselbe Stand wie der Installer oben.

### 🛰️ [Orbit Defender](https://github.com/Momik-jpg/orbit-defender-monogame)
**Interaktive Spielmechanik · C# / MonoGame**

Ein Arcade-Spiel mit Gegnern, Kollisionen, steigender Schwierigkeit und persistenten Highscores.

**Mein Beitrag:** Beschädigte oder nicht lesbare Highscore-Dateien werden nicht überschrieben. [Regressionstests](https://github.com/Momik-jpg/orbit-defender-monogame/pull/3) prüfen, dass die Originaldatei erhalten bleibt und nach der Reparatur neue Scores gespeichert werden können. [16 Tests im Merge-Build](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/38769822549/job/116542392514).

**Bedienung im kleinen Fenster:** Im [Linux-Fenstertest](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/47751834950/job/146406215718) blieben Steuerung und alle zehn Demo-Ranglistenplätze bei 480 × 640 Pixeln sichtbar. Ein separater [Linux-Spieltest mit virtuellem Controller](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/47815793209) prüft die Pause beim Trennen und das bewusste Fortsetzen.

[Gerenderte Spielszene (CI-Vorschau)](https://github.com/Momik-jpg/orbit-defender-monogame/blob/345fae53770c675ed56af5187ca3e5a0aba035e2/docs/orbit-defender-gameplay.png) · [Gerendertes Ranglistenbild (640 × 360)](assets/orbit-defender-menu-qa.png) · [Code, Steuerung & lokaler Start](https://github.com/Momik-jpg/orbit-defender-monogame#readme)

### 🌍 [CO₂-Datenanalyse](https://github.com/Momik-jpg/LB259)
**Modelle kritisch auswerten · Python / scikit-learn / Jupyter**

Ein Schulprojekt mit öffentlichen Daten von Our World in Data. Ich vergleiche lineare Regression und Entscheidungsbäume und prüfe die Modelle auf getrennten Ländergruppen.

**Mein Beitrag:** Datenbereinigung, explorative Analyse, Modellvergleich und strengere Ländergruppen-Validierung.

**Grenze:** Das Demo-Sample mit 1'000 Zeilen ist nicht repräsentativ; die Ergebnisse sind keine belastbare globale Emissionsprognose.

[Ergebnisse für fünf Länderaufteilungen](https://github.com/Momik-jpg/LB259/blob/b501c84781c5c834b4f387af0b577fa45925ad5a/plots/country-holdout-sensitivity.svg) · [Notebooks & Reproduktion](https://github.com/Momik-jpg/LB259#readme) · [Validierung mit einfacher Vergleichsmethode (PR)](https://github.com/Momik-jpg/LB259/pull/3)

### 🏘️ [Heimatschutz Aargau](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB)
**Kommunale Baugesuche für die manuelle Prüfung vorbereiten · JavaScript / Node.js / SQLite**

Teamprototyp mit Quellen, Arbeitsliste und Fallnotizen. Der [Browser-Test](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/actions/runs/47796133643/job/146550217847) prüft die lokale Demo bei 320 und 390 Pixeln mit fiktiven Fällen und ohne Live-Sync. [Bildvorschau ohne Installation](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/blob/f5cb24966557103a3ea914a1ca9586a42937fdb6/docs/arbeitsliste-vorschau.md) · [Lokale Demo starten](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/pull/28).

**Prüfbeispiel:** Im [gemeinsamen Prüfstand](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/tree/2410a04bce2dd598991573a46cdf216800bc50f8) bleibt ein fiktiver Fall vom HTML-Import bis zum belegten Fristende sichtbar. Auch die Tastaturbedienung der 320-Pixel-Demo ist geprüft.

### Weiterer Einblick ohne Installation

- **ToDo Manager · C#**: [Konsolen-Demo](https://github.com/Momik-jpg/todo-manager-console/blob/2c97756308c918c14d1f8609d52dfb59c1328247/docs/demo-transcript.md) zeigt Suchen, Filtern und einen temporären Demo-Eintrag.

## Gemeinsam besser bauen 🌿

Ich arbeite auch an bestehenden Open-Source-Projekten mit:

- **[DevView · Kotlin / OpenAPI](https://github.com/worldline/devview/pull/131):** Im Review habe ich fehlerhafte OpenAPI-Referenzen und einen Fehler bei verschachtelten Referenzen zwischen Dateien gefunden. Vor dem Merge ergänzte der Maintainer Korrekturen und [Regressionstests](https://github.com/worldline/devview/commit/fa78338).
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

- **[Exam Countdown](https://github.com/Momik-jpg/TestColdown):** an Android app for exams, schedules, reminders, widgets and iCal synchronisation. Technical focus: time-based behaviour, delta sync and encrypted local calendar URLs. [App screenshots, no installation](https://testcoldown-work-30min.andrin875272.chatgpt.site/#ansichten) · [Android beta 15](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15). [Android 14 emulator evidence](https://github.com/Momik-jpg/TestColdown/actions/runs/47631259131/job/146025156579) covers 200% text in landscape and encrypted backup/restore with fictional data, separate from the beta release. A [combined review build](https://github.com/Momik-jpg/TestColdown/tree/cccf4279bb0a5c5bf93a6652efc295c8e5b29c5f) passed 209 local automated checks covering calendar import, conflict visibility and the agenda rollover at Zurich midnight.
- **[Codex Simple Accounts](https://github.com/Momik-jpg/Codex-Simple-Accounts):** an independent Windows utility for managing local Codex accounts, with a tray menu and task routing for model and reasoning effort selection. Technical focus: DPAPI encryption, atomic authentication replacement and a cancellable switching flow. [Unsigned v1.6.0 test installer and checksums](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0). [145 Windows tests and 57 offline tests](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/47620746260/job/145991027007) in the combined review build, including current screen-reader labels after profile renames. Not the same build as the installer above.
- **[Orbit Defender](https://github.com/Momik-jpg/orbit-defender-monogame):** a C# / MonoGame arcade game. I added [a fix and regression tests](https://github.com/Momik-jpg/orbit-defender-monogame/pull/3) that keep damaged or unreadable high-score data intact. [Rendered gameplay preview (CI)](https://github.com/Momik-jpg/orbit-defender-monogame/blob/345fae53770c675ed56af5187ca3e5a0aba035e2/docs/orbit-defender-gameplay.png) · [Rendered leaderboard with fictional names](assets/orbit-defender-menu-qa.png). [Linux test with a virtual controller](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/47815793209) verifies pausing on disconnect and intentionally resuming.
- **[CO₂ Data Analysis](https://github.com/Momik-jpg/LB259):** a Python school project using Our World in Data. My contribution includes data cleaning, exploratory analysis, model comparison and validation on separate country groups. The 1,000-row demo sample is not representative and does not support reliable global emissions forecasts. [Results for five country splits](https://github.com/Momik-jpg/LB259/blob/b501c84781c5c834b4f387af0b577fa45925ad5a/plots/country-holdout-sensitivity.svg).
- **[Heimatschutz Aargau prototype](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB):** a Node.js/SQLite team project preparing municipal applications for manual review. The [browser check](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/actions/runs/47796133643/job/146550217847) covers the local demo at 320 and 390 px using fictional records without live sync. [Screenshot with fictional cases](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/blob/f5cb24966557103a3ea914a1ca9586a42937fdb6/docs/arbeitsliste-vorschau.md) · [Run the local demo](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/pull/28). A [combined review build](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/tree/2410a04bce2dd598991573a46cdf216800bc50f8) tests the fictional case from HTML import to the end of public inspection and keyboard use in the 320 px demo.

### Another preview, no installation

- **ToDo Manager · C#**: [Console transcript](https://github.com/Momik-jpg/todo-manager-console/blob/2c97756308c918c14d1f8609d52dfb59c1328247/docs/demo-transcript.md) covering search, filtering and a temporary demo task.

### Open-source participation

- **[DevView · Kotlin / OpenAPI](https://github.com/worldline/devview/pull/131):** I found two reference-resolution defects in review. The maintainer added fixes and [regression tests](https://github.com/worldline/devview/commit/fa78338) before merging.
- **[UMR · Java / Forge](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod/pull/3):** a Minecraft mod built with Aleksandar Nikolic. I separated client-only registration from the common entry point and added regression tests.

### How I work

Understand the user's problem, build manageable components, check edge cases and document setup and limitations.

I'm currently improving automated testing, maintainable architecture and release quality.

</details>
