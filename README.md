<picture>
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/profile-header-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/profile-header-mobile.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-header-workspace-hq.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile-header-workspace-light.png">
  <img alt="Andrin Maag – IMS-Schüler mit Fokus auf C#, Kotlin, Android und Python" src="assets/profile-header-workspace-light.png">
</picture>

<div align="center">

# Hallo, ich bin Andrin.
Ich bin IMS-Schüler aus dem Aargau. Ich entwickle Android-Apps, Windows-Werkzeuge und Spiele – besonders gerne Software, die ein konkretes Problem im Alltag löst.

`Kotlin` &nbsp; `Android` &nbsp; `C#` &nbsp; `.NET` &nbsp; `Python` &nbsp; `Jupyter`

[**Projekte**](#user-content-projekte) &nbsp;·&nbsp; [**Open Source**](#user-content-open-source) &nbsp;·&nbsp; [**Arbeitsweise**](#user-content-arbeitsweise) &nbsp;·&nbsp; [**English**](#user-content-english) &nbsp;·&nbsp; [**Alle Repositories**](https://github.com/Momik-jpg?tab=repositories)

</div>

> **Ich suche ein IMS-Praktikum in der Applikationsentwicklung ab August 2027 in der Schweiz.**<br>
> **Mein Fokus:** Kotlin und Android · C# und .NET · Python für Datenanalyse

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/activity/activity-de-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/activity/activity-de-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/activity-de-dark.svg">
  <img alt="GitHub-Aktivität der letzten 12 Monate: Beitragskalender, Beiträge, Commits, Pull Requests, längste Serie und meistgenutzte Sprachen. Täglich automatisch aktualisiert." src="assets/activity/activity-de-light.svg" width="100%">
</picture>

<a name="projekte"></a>

## Ausgewählte Projekte
Direkt ansehen, ohne etwas zu installieren:

- [Prüfungs-Countdown: App-Ansichten](https://testcoldown-work-30min.andrin875272.chatgpt.site/#ansichten)
- [Codex Simple Accounts: Windows-Vorschau](https://github.com/Momik-jpg/Codex-Simple-Accounts#readme)
- [Orbit Defender: Spielszene](https://github.com/Momik-jpg/orbit-defender-monogame/blob/345fae53770c675ed56af5187ca3e5a0aba035e2/docs/orbit-defender-gameplay.png)
- [CO₂-Analyse: Modellvergleich](https://github.com/Momik-jpg/LB259/blob/64ecce8317f31e9b81c3ea503a67dd38fb67c709/plots/country-holdout-sensitivity.svg)
- [Heimatschutz Aargau: Quellen und Arbeitsliste](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB#readme)

<sub>Von der kleinen Idee bis zum überprüfbaren Ergebnis · Die Prüfnachweise unter jedem Projekt lassen sich aufklappen.</sub>

<br>

<a href="https://github.com/Momik-jpg/TestColdown"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/testcoldown-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/testcoldown-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/testcoldown-dark.svg">
  <img alt="Projekt 1 von 5: TestColdown · Kotlin, Android, iCal" src="assets/covers/testcoldown-light.svg" width="100%">
</picture></a>

### [Prüfungs-Countdown](https://github.com/Momik-jpg/TestColdown)
**Schulalltag organisieren · Kotlin / Android**

Eine Android-App für Prüfungen, Stundenplan und Erinnerungen. Dazu kommen Widgets, Notenberechnung und iCal-Synchronisation.

**Technischer Schwerpunkt:** zeitabhängige Abläufe, Delta-Sync und lokal verschlüsselte iCal-Links.

[App-Ansichten ohne Installation](https://testcoldown-work-30min.andrin875272.chatgpt.site/#ansichten) · [Code & Einrichtung](https://github.com/Momik-jpg/TestColdown#readme) · [Android-Beta 15](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15)

<details>
<summary><b>Prüfnachweise</b> · zwei Android-14-Emulatortests</summary>

**Beispieltest:** Der [Android-14-Emulator](https://github.com/Momik-jpg/TestColdown/actions/runs/47621111124/job/145993377003) prüft den verschlüsselten `.ecbkp`-Export nach einer Drehung im Android-Dateidialog, lehnt ein falsches Passwort ab und bestätigt die Wiederherstellung nach Neustart. Das ist der Prüfstand mit fiktiven Daten, kein neuer Beta-Release.

**Geprüft:** Im [Android-14-Emulatortest](https://github.com/Momik-jpg/TestColdown/actions/runs/47631259131) liess sich eine fiktive Prüfung offline speichern, bei 200 % Schrift im Querformat bearbeiten und nach dem Neustart wiederfinden. Geprüft wurde der integrierte Prüfstand, nicht das veröffentlichte Beta-APK.

</details>

<br>

<a href="https://github.com/Momik-jpg/Codex-Simple-Accounts"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/codex-simple-accounts-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/codex-simple-accounts-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/codex-simple-accounts-dark.svg">
  <img alt="Projekt 2 von 5: Codex-Simple-Accounts · C#, .NET, Windows" src="assets/covers/codex-simple-accounts-light.svg" width="100%">
</picture></a>

### [Codex Simple Accounts](https://github.com/Momik-jpg/Codex-Simple-Accounts)
**Lokale Windows-Werkzeuge · C# / .NET**

Eine unabhängige Windows-App zum Verwalten und Wechseln lokaler Codex-Konten, mit Tray-Menü und Aufgabenrouter für die Modell- und Denkstufenwahl.

**Technischer Schwerpunkt:** DPAPI-Verschlüsselung, atomarer Austausch der Anmeldung und ein abbrechbarer Wechselablauf.

[Code & Einrichtung](https://github.com/Momik-jpg/Codex-Simple-Accounts#readme) · [Test-Installer v1.6.0 (unsigniert) und Prüfsummen](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0) · [Wiederherstellung bei fehlerhaften Einstellungen](https://github.com/Momik-jpg/Codex-Simple-Accounts/pull/4)

<details>
<summary><b>Prüfnachweise</b> · 173 .NET-Tests, 57 Python-Tests, Installertest</summary>

**Prüfnachweis:** [173 .NET-Tests unter Windows und 57 Python-Offline-Tests](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/48134000672/job/147717449600) bestanden auf `main`. Der native Aufgabenstarter bleibt bei fehlenden Router-Dateien geöffnet und erlaubt einen erneuten Versuch. Der separate [Windows-Installertest](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/48059113136) prüft v1.6.0 bei Erstinstallation, Upgrade von v1.5.5, Deinstallation und erneuter Installation.

</details>

<br>

<a href="https://github.com/Momik-jpg/orbit-defender-monogame"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/orbit-defender-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/orbit-defender-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/orbit-defender-dark.svg">
  <img alt="Projekt 3 von 5: orbit-defender-monogame · C#, MonoGame" src="assets/covers/orbit-defender-light.svg" width="100%">
</picture></a>

### [Orbit Defender](https://github.com/Momik-jpg/orbit-defender-monogame)
**Interaktive Spielmechanik · C# / MonoGame**

Ein Arcade-Spiel mit Gegnern, Kollisionen, steigender Schwierigkeit und persistenten Highscores.

**Mein Beitrag:** Beschädigte oder nicht lesbare Highscore-Dateien werden nicht überschrieben. [Regressionstests](https://github.com/Momik-jpg/orbit-defender-monogame/pull/3) prüfen, dass die Originaldatei erhalten bleibt und nach der Reparatur neue Scores gespeichert werden können. [16 Tests im Merge-Build](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/38769822549/job/116542392514).

[Gerenderte Spielszene (CI-Vorschau)](https://github.com/Momik-jpg/orbit-defender-monogame/blob/345fae53770c675ed56af5187ca3e5a0aba035e2/docs/orbit-defender-gameplay.png) · [Spielmenü mit Demo-Werten](https://github.com/Momik-jpg/orbit-defender-monogame/blob/60e8151acadd0e874e4e42cec2b66c5e495006f8/docs/orbit-defender-menu-small.png) · [Code, Steuerung & lokaler Start](https://github.com/Momik-jpg/orbit-defender-monogame#readme)

<details>
<summary><b>Prüfnachweise</b> · kleines Fenster und Controller unter Linux</summary>

**Bedienung im kleinen Fenster:** Im [automatischen Linux-Fenstertest](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/47751834950) bleiben die Steuerung und alle zehn Demo-Ranglistenplätze auch bei 480 × 640 Pixeln sichtbar.

**Controller:** Der [Linux-OpenGL-Test mit virtuellem SDL-Controller](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/48133999530/job/147717447792) bestätigt, dass das Spiel beim Wiederverbinden mit gehaltener Starttaste pausiert bleibt. Ein erneuter Tastendruck setzt das Spiel fort.

</details>

<br>

<a href="https://github.com/Momik-jpg/LB259"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/co2-analysis-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/co2-analysis-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/co2-analysis-dark.svg">
  <img alt="Projekt 4 von 5: LB259 · Python, scikit-learn, Jupyter" src="assets/covers/co2-analysis-light.svg" width="100%">
</picture></a>

### [CO₂-Datenanalyse](https://github.com/Momik-jpg/LB259)
**Modelle kritisch auswerten · Python / scikit-learn / Jupyter**

Ein Schulprojekt mit öffentlichen Daten von Our World in Data. Ich vergleiche lineare Regression und Entscheidungsbäume und prüfe die Modelle auf getrennten Ländergruppen.

**Mein Beitrag:** Datenbereinigung, explorative Analyse, Modellvergleich und strengere Ländergruppen-Validierung.

> **Grenze:** Das Demo-Sample mit 1'000 Zeilen ist nicht repräsentativ; die Ergebnisse sind keine belastbare globale Emissionsprognose.

[Ergebnisse für fünf Länderaufteilungen](https://github.com/Momik-jpg/LB259/blob/64ecce8317f31e9b81c3ea503a67dd38fb67c709/plots/country-holdout-sensitivity.svg) · [Notebooks & Reproduktion](https://github.com/Momik-jpg/LB259#readme)

<details>
<summary><b>Prüfnachweise</b> · Länder-Holdout und Median-Baseline</summary>

[Validierung mit einfacher Vergleichsmethode (PR)](https://github.com/Momik-jpg/LB259/pull/3) · [Validierungscode mit Länder-Holdout und Median-Baseline](https://github.com/Momik-jpg/LB259/blob/31c9ef46352087bccb87baaa3a546eb7292e1710/validate_model.py)

</details>

<br>

<a href="https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/heimatschutz-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/heimatschutz-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/heimatschutz-dark.svg">
  <img alt="Projekt 5 von 5: Projekt-Heimatschutz-ANAMB · Node.js, SQLite" src="assets/covers/heimatschutz-light.svg" width="100%">
</picture></a>

### [Baugesuche für den Heimatschutz Aargau](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB)
**Quellen nachvollziehbar auswerten · JavaScript / Node.js / SQLite**

Ein Teamprototyp, der kommunale Baugesuche für die manuelle Prüfung vorsortiert. Im gemeinsamen Prüfstand bleiben Publikationsdatum und Frist unterscheidbar, und begonnene Notizen bleiben beim richtigen Gesuch.

[Code & Projektbeschreibung](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB#readme) · [Gemeinsamer Prüflauf mit Beispieldaten](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/actions/runs/47651319930) · [Arbeitsliste mit fiktiven Gesuchen ansehen](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/blob/main/docs/arbeitsliste-vorschau.md)

### ToDo Manager ohne Installation

- **ToDo Manager · C#**: [Konsolen-Demo](https://github.com/Momik-jpg/todo-manager-console/blob/2c97756308c918c14d1f8609d52dfb59c1328247/docs/demo-transcript.md) zeigt Suchen, Filtern und einen temporären Demo-Eintrag.

<a name="open-source"></a>

## Gemeinsam besser bauen
Ich arbeite auch an bestehenden Open-Source-Projekten mit:

- **[DevView · Kotlin / OpenAPI](https://github.com/worldline/devview/pull/131):** Im Review habe ich fehlerhafte OpenAPI-Referenzen und einen Fehler bei verschachtelten Referenzen zwischen Dateien gefunden. Vor dem Merge ergänzte der Maintainer [die Prüfung der Referenzpfade](https://github.com/worldline/devview/commit/ead88d9b31a684622a212b2e668c3602141480f1) und [die relative Auflösung verschachtelter Referenzen](https://github.com/worldline/devview/commit/fa78338cdffe3cadf2dd8cdefb06a241bae7d0b2), jeweils mit Regressionstests.
- **[UMR · Java / Forge](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod):** gemeinsames Minecraft-Mod-Projekt mit Aleksandar Nikolic. Ich habe die Client-Registrierung vom gemeinsamen Mod-Einstieg getrennt und die Grenze mit [Regressionstests](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod/pull/3) abgesichert.

Kleine Beiträge zählen für mich, wenn sie das Projekt verständlicher, zuverlässiger oder leichter wartbar machen.

<a name="arbeitsweise"></a>

## Wie ich arbeite

1. **Verstehen:** Was brauchen die Nutzer, und welche Einschränkungen gibt es?
2. **Umsetzen:** Funktionen in überschaubare Komponenten aufteilen.
3. **Prüfen:** Randfälle, Fehlerbehandlung und Bedienung kontrollieren.
4. **Dokumentieren:** Einrichtung, Entscheidungen und bekannte Grenzen erklären.

Aktuell vertiefe ich automatisierte Tests, wartbare Architektur und die Qualität von Releases.

<div align="center">

<br>

**Offen für ein IMS-Praktikum in der Applikationsentwicklung ab August 2027.**<br>
[Alle Repositories ansehen](https://github.com/Momik-jpg?tab=repositories)

<br>

</div>

---

<a name="english"></a>

<details>
<summary><strong>English · About me and my projects</strong></summary>

## Hi, I'm Andrin.

I'm an IMS student from Aargau, Switzerland. I build Android apps, Windows utilities and games, with a focus on software that solves practical problems.

> **I'm looking for an IMS application development internship in Switzerland starting August 2027.**<br>
> **Focus:** Kotlin and Android · C# and .NET · Python for data analysis

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/activity/activity-en-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/activity/activity-en-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity/activity-en-dark.svg">
  <img alt="GitHub activity in the last 12 months: contribution calendar, contributions, commits, pull requests, longest streak and most used languages. Updated automatically every day." src="assets/activity/activity-en-light.svg" width="100%">
</picture>

### Selected projects

<a href="https://github.com/Momik-jpg/TestColdown"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/testcoldown-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/testcoldown-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/testcoldown-dark.svg">
  <img alt="Project 1 of 5: TestColdown · Kotlin, Android, iCal" src="assets/covers/testcoldown-light.svg" width="100%">
</picture></a>

#### [Exam Countdown](https://github.com/Momik-jpg/TestColdown)

An Android app for exams, schedules, reminders, widgets and iCal synchronisation. Technical focus: time-based behaviour, delta sync and encrypted local calendar URLs.

[App screenshots, no installation](https://testcoldown-work-30min.andrin875272.chatgpt.site/#ansichten) · [Android beta 15](https://github.com/Momik-jpg/TestColdown/releases/tag/test-v1.6.15-beta.15)

**Verified:** [Encrypted `.ecbkp` export after rotation and verified restore](https://github.com/Momik-jpg/TestColdown/actions/runs/47621111124/job/145993377003) on an Android 14 emulator with fictional data, separate from the beta release.

<a href="https://github.com/Momik-jpg/Codex-Simple-Accounts"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/codex-simple-accounts-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/codex-simple-accounts-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/codex-simple-accounts-dark.svg">
  <img alt="Project 2 of 5: Codex-Simple-Accounts · C#, .NET, Windows" src="assets/covers/codex-simple-accounts-light.svg" width="100%">
</picture></a>

#### [Codex Simple Accounts](https://github.com/Momik-jpg/Codex-Simple-Accounts)

An independent Windows utility for managing local Codex accounts, with a tray menu and task routing for model and reasoning effort selection. Technical focus: DPAPI encryption, atomic authentication replacement and a cancellable switching flow.

[Unsigned v1.6.0 test installer and checksums](https://github.com/Momik-jpg/Codex-Simple-Accounts/releases/tag/v1.6.0)

**Verified:** [173 Windows .NET tests and 57 offline Python tests](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/48134000672/job/147717449600) passed on `main`. The native task dialog stays open and supports retry when its router files are missing. A separate [Windows installer test](https://github.com/Momik-jpg/Codex-Simple-Accounts/actions/runs/48059113136) verifies clean installation, upgrade from v1.5.5, uninstall and reinstall for v1.6.0.

<a href="https://github.com/Momik-jpg/orbit-defender-monogame"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/orbit-defender-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/orbit-defender-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/orbit-defender-dark.svg">
  <img alt="Project 3 of 5: orbit-defender-monogame · C#, MonoGame" src="assets/covers/orbit-defender-light.svg" width="100%">
</picture></a>

#### [Orbit Defender](https://github.com/Momik-jpg/orbit-defender-monogame)

A C# / MonoGame arcade game. I added [a fix and regression tests](https://github.com/Momik-jpg/orbit-defender-monogame/pull/3) that keep damaged or unreadable high-score data intact.

[Rendered gameplay preview (CI)](https://github.com/Momik-jpg/orbit-defender-monogame/blob/345fae53770c675ed56af5187ca3e5a0aba035e2/docs/orbit-defender-gameplay.png)

**Verified:** The [Linux OpenGL test with a virtual SDL controller](https://github.com/Momik-jpg/orbit-defender-monogame/actions/runs/48133999530/job/147717447792) verifies that reconnecting with Start held keeps the game paused until a new press.

<a href="https://github.com/Momik-jpg/LB259"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/co2-analysis-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/co2-analysis-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/co2-analysis-dark.svg">
  <img alt="Project 4 of 5: LB259 · Python, scikit-learn, Jupyter" src="assets/covers/co2-analysis-light.svg" width="100%">
</picture></a>

#### [CO₂ Data Analysis](https://github.com/Momik-jpg/LB259)

A Python school project using Our World in Data. My contribution includes data cleaning, exploratory analysis, model comparison and validation on separate country groups.

> The 1,000-row demo sample is not representative and does not support reliable global emissions forecasts.

[Results for five country splits](https://github.com/Momik-jpg/LB259/blob/64ecce8317f31e9b81c3ea503a67dd38fb67c709/plots/country-holdout-sensitivity.svg)

<a href="https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/covers/heimatschutz-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/covers/heimatschutz-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/covers/heimatschutz-dark.svg">
  <img alt="Project 5 of 5: Projekt-Heimatschutz-ANAMB · Node.js, SQLite" src="assets/covers/heimatschutz-light.svg" width="100%">
</picture></a>

#### [Heimatschutz Aargau prototype](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB)

A Node.js/SQLite team project for preparing municipal building applications for manual review.

[Worklist preview with fictional applications](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/blob/main/docs/arbeitsliste-vorschau.md)

**Verified:** The [combined review run](https://github.com/Momik-jpg/Projekt-Heimatschutz-ANAMB/actions/runs/47651319930) uses sample data to verify that dates stay distinguishable and draft notes follow the right case.

### ToDo Manager preview

- **ToDo Manager · C#**: [Console transcript](https://github.com/Momik-jpg/todo-manager-console/blob/2c97756308c918c14d1f8609d52dfb59c1328247/docs/demo-transcript.md) covering search, filtering and a temporary demo task.

### Open-source participation

- **[DevView · Kotlin / OpenAPI](https://github.com/worldline/devview/pull/131):** I found two reference-resolution defects in review. The maintainer added [validation of reference paths](https://github.com/worldline/devview/commit/ead88d9b31a684622a212b2e668c3602141480f1) and [resolution relative to the containing document](https://github.com/worldline/devview/commit/fa78338cdffe3cadf2dd8cdefb06a241bae7d0b2), with regression tests, before merging.
- **[UMR · Java / Forge](https://github.com/AleksZyro/UMR-Useless-mobs-reworked-Mod/pull/3):** a Minecraft mod built with Aleksandar Nikolic. I separated client-only registration from the common entry point and added regression tests.

### How I work

1. **Understand** the user's problem.
2. **Build** manageable components.
3. **Check** edge cases.
4. **Document** setup and limitations.

I'm currently improving automated testing, maintainable architecture and release quality.

</details>
