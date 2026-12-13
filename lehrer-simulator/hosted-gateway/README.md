# SchoolSim Sprachgateway (v0.26)
Optionaler CPU-Docker-Dienst. GitHub Pages stellt nur das Spiel bereit. Der Dienst verarbeitet fiktive Spieldialoge, generiert Pocket-TTS-WAVs und optional Whisper-Transkripte. Keine echten personenbezogenen Schülerdaten eingeben.

1. Docker-Hosting mit genügend RAM/CPU bereitstellen. Anbieter muss HTTPS und laufende Container unterstützen; Kosten/Schlafmodus vorab prüfen. Kein Hosting wurde eingerichtet.
2. Verzeichnis als Docker-Build-Kontext wählen. Umgebungsvariable `SCHOOLSIM_ACCESS_CODE` mit privat erzeugtem zufälligem Code (mindestens 16 Zeichen) setzen. `SCHOOLSIM_ORIGIN=https://repsivgame-ship-it.github.io`, optional `ENABLE_STT=0` für nur TTS. Keine Codes ins Repo.
3. HTTPS-URL im Spiel unter Einstellungen > Online-Sprachserver eintragen, Zugangscode eingeben, verbinden. Der Code bleibt in dieser Browsersitzung. Keine öffentliche Freigabe des Codes.
4. Modelle werden beim Start bzw. beim ersten STT-Aufruf heruntergeladen. Ressourcenbedarf, Startzeiten, Anbieterlimits und echte Mikrofon-/Hörqualität müssen auf dem gewählten Host getestet werden. Kein unbegrenzter Gratisdienst versprochen.

Die API ist auf bekannte Routen begrenzt, hat Zugangscode, CORS-Whitelist, Größen- und Rate-Limits. Für öffentliche Nutzung durch viele Spieler zusätzlich Nutzerkonten, pro Nutzer Quoten und Monitoring vorsehen. Keine IP-basierte Authentifizierung allein. Der optionale Gateway-Code wurde noch nicht auf einem echten Host getestet.
