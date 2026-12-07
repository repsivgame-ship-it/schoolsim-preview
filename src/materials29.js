/* Original didactic materials for fictional school simulation. Not official NRW curriculum mapping. */
(function(root){'use strict';const E=root.SchoolSim;const modules=[
  {
    "id": "mat29-mat-place",
    "subject": "Mathematik",
    "min": 1,
    "max": 4,
    "title": "Zahlen und Stellenwerte",
    "intro": "Lege 42 mit Zehnern und Einern.",
    "facts": [
      "Eine Zehnerstelle steht für zehn Einer.",
      "Die Einerstelle zeigt einzelne Einheiten.",
      "Zahlen kann man zerlegen und vergleichen."
    ],
    "tasks": [
      {
        "prompt": "Was bedeutet die 4 in 42?",
        "correct": "Vier Zehner, also 40.",
        "wrong": "Vier Einer.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Zerlege 67 in Zehner und Einer.",
        "correct": "60 + 7.",
        "wrong": "6 + 7.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Zahl ist größer: 38 oder 83?",
        "correct": "83.",
        "wrong": "38.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Welche Zahl entsteht aus 9 Zehnern und 2 Einern?",
        "correct": "92.",
        "wrong": "29.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Ergänze 45 bis zum nächsten Zehner.",
        "correct": "5.",
        "wrong": "10.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was ist 100 minus 30?",
        "correct": "70.",
        "wrong": "97.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-mat-times",
    "subject": "Mathematik",
    "min": 2,
    "max": 4,
    "title": "Einmaleins und Division",
    "intro": "Vier Tische mit je drei Stiften: Wie viele Stifte?",
    "facts": [
      "Multiplikation fasst gleich große Gruppen zusammen.",
      "Division kann eine Menge gleichmäßig aufteilen.",
      "Multiplikation und Division sind Umkehroperationen."
    ],
    "tasks": [
      {
        "prompt": "4 · 3",
        "correct": "12",
        "wrong": "7",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "6 · 7",
        "correct": "42",
        "wrong": "36",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "24 : 6",
        "correct": "4",
        "wrong": "6",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Fünf Kinder bekommen je acht Karten. Wie viele Karten?",
        "correct": "40",
        "wrong": "13",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "36 Karten werden auf vier Kinder verteilt. Wie viele je Kind?",
        "correct": "9",
        "wrong": "8",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Welche Rechnung prüft 56 : 7 = 8?",
        "correct": "7 · 8 = 56.",
        "wrong": "56 · 7 = 8.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-mat-percent",
    "subject": "Mathematik",
    "min": 6,
    "max": 10,
    "title": "Prozentrechnung und Rabatte",
    "intro": "Ein Pulli kostet 40 Euro und ist um 25 Prozent reduziert.",
    "facts": [
      "100 Prozent entsprechen dem Grundwert.",
      "Prozentwert = Grundwert mal Prozentsatz geteilt durch 100.",
      "Bei einem Rabatt zieht man den Prozentwert vom Ausgangspreis ab."
    ],
    "tasks": [
      {
        "prompt": "Was sind 25 % von 40 €?",
        "correct": "10 €",
        "wrong": "25 €",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was sind 10 % von 250?",
        "correct": "25",
        "wrong": "10",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "80 € minus 15 % Rabatt ergeben welchen Preis?",
        "correct": "68 €",
        "wrong": "65 €",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "20 von 80 entsprechen wie viel Prozent?",
        "correct": "25 %",
        "wrong": "20 %",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "12 € sind 30 % von welchem Grundwert?",
        "correct": "40 €",
        "wrong": "36 €",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Ein Preis steigt von 50 auf 60 €. Um wie viel Prozent?",
        "correct": "20 %",
        "wrong": "10 %",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-mat-linear",
    "subject": "Mathematik",
    "min": 7,
    "max": 10,
    "title": "Lineare Funktionen",
    "intro": "Ein Fahrradverleih verlangt 5 Euro Grundgebühr und 3 Euro je Stunde.",
    "facts": [
      "Eine lineare Funktion hat die Form y = mx + b.",
      "m ist die Steigung.",
      "b ist der y-Achsenabschnitt."
    ],
    "tasks": [
      {
        "prompt": "Was ist die Steigung von y = 3x + 5?",
        "correct": "3",
        "wrong": "5",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Berechne y für x = 4 bei y = 2x - 1.",
        "correct": "7",
        "wrong": "8",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wo schneidet y = -2x + 6 die y-Achse?",
        "correct": "Bei (0; 6).",
        "wrong": "Bei (6; 0).",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Bestimme die Steigung zwischen (1; 2) und (3; 6).",
        "correct": "2",
        "wrong": "4",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Wann ist y = 4x + 8 gleich null?",
        "correct": "x = -2.",
        "wrong": "x = 2.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was kosten vier Stunden beim Fahrradverleih?",
        "correct": "17 €",
        "wrong": "12 €",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-mat-quad",
    "subject": "Mathematik",
    "min": 9,
    "max": 13,
    "title": "Quadratische Funktionen",
    "intro": "Vergleiche die Werte von x² für x = -2, 0 und 2.",
    "facts": [
      "Der Graph einer quadratischen Funktion ist eine Parabel.",
      "Bei y = ax² bestimmt das Vorzeichen von a die Öffnungsrichtung.",
      "Nullstellen erfüllen f(x) = 0."
    ],
    "tasks": [
      {
        "prompt": "Berechne (-3)².",
        "correct": "9",
        "wrong": "-9",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wie öffnet sich y = -2x²?",
        "correct": "Nach unten.",
        "wrong": "Nach oben.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Bestimme die Nullstellen von x² - 16.",
        "correct": "-4 und 4.",
        "wrong": "Nur 4.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Wo liegt der Scheitel von y = (x - 3)² + 2?",
        "correct": "(3; 2)",
        "wrong": "(-3; 2)",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Löse x² = 25.",
        "correct": "x = -5 oder x = 5.",
        "wrong": "x = 25.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Welcher Graph ist schmaler: y = x² oder y = 3x²?",
        "correct": "y = 3x².",
        "wrong": "y = x².",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-mat-stat",
    "subject": "Mathematik",
    "min": 5,
    "max": 13,
    "title": "Daten, Mittelwert und Median",
    "intro": "Vier Lernende lesen 2, 3, 5 und 10 Bücher.",
    "facts": [
      "Das arithmetische Mittel ist die Summe geteilt durch die Anzahl.",
      "Der Median liegt in der Mitte sortierter Daten.",
      "Ausreißer können den Mittelwert stark beeinflussen."
    ],
    "tasks": [
      {
        "prompt": "Mittelwert von 2, 3, 5, 10?",
        "correct": "5",
        "wrong": "4",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Median von 1, 4, 8?",
        "correct": "4",
        "wrong": "8",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Spannweite von 3, 7, 9?",
        "correct": "6",
        "wrong": "9",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Median von 2, 4, 8, 10?",
        "correct": "6",
        "wrong": "4",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Welches Maß ist bei extremen Ausreißern meist robuster?",
        "correct": "Median.",
        "wrong": "Arithmetisches Mittel.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Mittelwert von 10, 10, 20?",
        "correct": "40/3, ungefähr 13,33.",
        "wrong": "20.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-de-read",
    "subject": "Deutsch",
    "min": 1,
    "max": 4,
    "title": "Lesen und Textverstehen",
    "intro": "Lies: Mia packt ihren Ranzen. Draußen regnet es. Sie nimmt einen Schirm mit.",
    "facts": [
      "Genaues Lesen hilft, Informationen zu finden.",
      "Eine Antwort kann durch eine Textstelle belegt werden.",
      "Eine Überschrift soll zum Inhalt passen."
    ],
    "tasks": [
      {
        "prompt": "Wer packt den Ranzen?",
        "correct": "Mia.",
        "wrong": "Ihr Bruder.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Warum nimmt Mia einen Schirm mit?",
        "correct": "Weil es regnet.",
        "wrong": "Weil es schneit.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Überschrift passt: Ein Regentag oder Am Meer?",
        "correct": "Ein Regentag.",
        "wrong": "Am Meer.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was könnte Mia vor dem Verlassen prüfen?",
        "correct": "Ob sie alles eingepackt hat.",
        "wrong": "Ob der Mond scheint.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Welcher Gegenstand schützt vor Regen?",
        "correct": "Der Schirm.",
        "wrong": "Der Ranzen allein.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was steht ausdrücklich im Text: Mia geht zur Schule oder es regnet?",
        "correct": "Es regnet.",
        "wrong": "Mia geht zur Schule.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-de-sentence",
    "subject": "Deutsch",
    "min": 3,
    "max": 6,
    "title": "Satzglieder und Wortarten",
    "intro": "Untersuche: Der kleine Hund jagt den Ball.",
    "facts": [
      "Das Subjekt beantwortet die Frage Wer oder was?",
      "Das Prädikat enthält das finite Verb.",
      "Das Akkusativobjekt antwortet auf Wen oder was?"
    ],
    "tasks": [
      {
        "prompt": "Subjekt in Der kleine Hund jagt den Ball.",
        "correct": "Der kleine Hund.",
        "wrong": "Den Ball.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Prädikat im Beispielsatz?",
        "correct": "jagt.",
        "wrong": "kleine.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Akkusativobjekt im Beispielsatz?",
        "correct": "den Ball.",
        "wrong": "der Hund.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Wortart von schnell in Der schnelle Zug fährt?",
        "correct": "Adjektiv.",
        "wrong": "Nomen.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Setze den Satz ins Präteritum: Sie spielt.",
        "correct": "Sie spielte.",
        "wrong": "Sie hat gespielt.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Welches Wort ist ein Artikel: ein, laufen, schön?",
        "correct": "ein.",
        "wrong": "laufen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-de-text",
    "subject": "Deutsch",
    "min": 7,
    "max": 13,
    "title": "Sachtextanalyse",
    "intro": "Lies: Die Bibliothek verlängert ihre Öffnungszeiten, weil viele Jugendliche erst nachmittags kommen. Die Stadt erwartet höhere Personalkosten.",
    "facts": [
      "Sachtexte informieren, erklären oder argumentieren.",
      "Man unterscheidet Aussagen, Belege und Bewertungen.",
      "Eine Analyse untersucht Inhalt, Absicht und sprachliche Mittel."
    ],
    "tasks": [
      {
        "prompt": "Welche Veränderung wird beschrieben?",
        "correct": "Längere Öffnungszeiten.",
        "wrong": "Eine Schließung.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Welcher Grund wird genannt?",
        "correct": "Viele Jugendliche kommen erst nachmittags.",
        "wrong": "Es gibt weniger Bücher.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche mögliche Folge nennt der Text?",
        "correct": "Höhere Personalkosten.",
        "wrong": "Kostenlose Bücher.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was unterscheidet Inhaltsangabe und Bewertung?",
        "correct": "Inhaltsangabe fasst sachlich zusammen; Bewertung beurteilt.",
        "wrong": "Beides ist reine Meinung.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Ist Die Bibliothek ist toll eine überprüfbare Tatsachenbehauptung?",
        "correct": "Nein, es ist eine Wertung.",
        "wrong": "Ja, eindeutig.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Formuliere eine sachliche Kernaussage.",
        "correct": "Die Bibliothek öffnet wegen späterer Besucher länger.",
        "wrong": "Alle müssen länger arbeiten.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-en-present",
    "subject": "Englisch",
    "min": 3,
    "max": 6,
    "title": "Simple Present",
    "intro": "Talk about a normal school day.",
    "facts": [
      "Use the base form with I, you, we and they.",
      "With he, she and it usually add -s.",
      "Use do or does for questions."
    ],
    "tasks": [
      {
        "prompt": "She ___ (like) apples.",
        "correct": "likes",
        "wrong": "like",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "They ___ (play) football.",
        "correct": "play",
        "wrong": "plays",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "___ he live here?",
        "correct": "Does",
        "wrong": "Do",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Make negative: I like tea.",
        "correct": "I do not like tea.",
        "wrong": "I not like tea.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "He ___ (go) to school.",
        "correct": "goes",
        "wrong": "go",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Ask about reading: you read books.",
        "correct": "Do you read books?",
        "wrong": "Does you read books?",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-en-future",
    "subject": "Englisch",
    "min": 6,
    "max": 10,
    "title": "Going-to Future",
    "intro": "Tell a partner your plans for the weekend.",
    "facts": [
      "Use am, is or are + going to + base verb.",
      "Use it for intentions and plans.",
      "Questions begin with the form of be."
    ],
    "tasks": [
      {
        "prompt": "I ___ going to study.",
        "correct": "am",
        "wrong": "is",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "She is going to ___ (visit) London.",
        "correct": "visit",
        "wrong": "visits",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Make negative: We are going to swim.",
        "correct": "We are not going to swim.",
        "wrong": "We do not going to swim.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Ask: he is going to cook.",
        "correct": "Is he going to cook?",
        "wrong": "Does he going to cook?",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "They ___ going to play.",
        "correct": "are",
        "wrong": "is",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Translate: Ich werde morgen lernen (Plan).",
        "correct": "I am going to study tomorrow.",
        "wrong": "I going study tomorrow.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-en-argument",
    "subject": "Englisch",
    "min": 9,
    "max": 13,
    "title": "Writing an Opinion",
    "intro": "Should schools have a longer lunch break?",
    "facts": [
      "A clear opinion states a position.",
      "Reasons and examples support the position.",
      "Connectors such as however and therefore link ideas."
    ],
    "tasks": [
      {
        "prompt": "Which phrase introduces an opinion?",
        "correct": "In my opinion.",
        "wrong": "Yesterday at noon.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "What does however signal?",
        "correct": "A contrast.",
        "wrong": "A conclusion only.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Give a reason for longer breaks.",
        "correct": "Students have more time to eat and rest.",
        "wrong": "Because longer.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Which sentence is a conclusion?",
        "correct": "Therefore, a longer break could be helpful.",
        "wrong": "First, what is a break?",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Correct: Students has more time.",
        "correct": "Students have more time.",
        "wrong": "Students having more time.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Translate: Einerseits, andererseits.",
        "correct": "On the one hand, on the other hand.",
        "wrong": "One hand and other.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-geo-map",
    "subject": "Geografie",
    "min": 3,
    "max": 6,
    "title": "Karten und Orientierung",
    "intro": "Zeichne eine kleine Karte vom Schulhof.",
    "facts": [
      "Die Legende erklärt Kartensymbole.",
      "Der Maßstab vergleicht Karten- und Wirklichkeitsstrecke.",
      "Nordpfeil und Himmelsrichtungen helfen bei der Orientierung."
    ],
    "tasks": [
      {
        "prompt": "Wofür dient eine Legende?",
        "correct": "Sie erklärt Kartensymbole.",
        "wrong": "Sie zeigt die Uhrzeit.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Welche Richtung liegt gegenüber von Norden?",
        "correct": "Süden.",
        "wrong": "Osten.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "1 cm entspricht 100 m. Was entsprechen 3 cm?",
        "correct": "300 m.",
        "wrong": "30 m.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was zeigt ein Nordpfeil?",
        "correct": "Die Richtung nach Norden.",
        "wrong": "Die Höhe des Bergs.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was liegt zwischen Nord und Ost?",
        "correct": "Nordost.",
        "wrong": "Südwest.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum werden Straßen auf Karten vereinfacht dargestellt?",
        "correct": "Damit die Karte übersichtlich bleibt.",
        "wrong": "Damit Straßen kürzer werden.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-geo-climate",
    "subject": "Geografie",
    "min": 7,
    "max": 13,
    "title": "Wetter und Klima",
    "intro": "Vergleiche einen regnerischen Tag mit dem typischen Wetter einer Region über viele Jahre.",
    "facts": [
      "Wetter beschreibt den aktuellen Zustand der Atmosphäre.",
      "Klima beschreibt langfristige typische Wetterverhältnisse.",
      "Niederschlag und Temperatur sind wichtige Messgrößen."
    ],
    "tasks": [
      {
        "prompt": "Ist heutiger Regen Wetter oder Klima?",
        "correct": "Wetter.",
        "wrong": "Klima.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was zeigt ein Klimadiagramm typischerweise?",
        "correct": "Monatliche Temperatur- und Niederschlagswerte.",
        "wrong": "Nur die Windrichtung heute.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was misst ein Thermometer?",
        "correct": "Temperatur.",
        "wrong": "Niederschlag.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum beweist ein kalter Tag keine langfristige Abkühlung?",
        "correct": "Ein einzelner Tag ist kein langfristiger Trend.",
        "wrong": "Kälte beweist immer Klimawandel.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was ist eine sinnvolle Einheit für Niederschlag?",
        "correct": "Millimeter.",
        "wrong": "Grad Celsius.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Nenne zwei Klimaeinflüsse.",
        "correct": "Breitengrad und Höhenlage.",
        "wrong": "Straßennamen und Hausnummern.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-hist-sources",
    "subject": "Geschichte",
    "min": 5,
    "max": 8,
    "title": "Historische Quellen",
    "intro": "Vergleiche einen alten Brief mit einem heutigen Schulbuchtext über dieselbe Zeit.",
    "facts": [
      "Quellen stammen aus der untersuchten Vergangenheit oder bezeugen sie.",
      "Darstellungen erklären Vergangenheit nachträglich.",
      "Quellen müssen hinsichtlich Herkunft, Absicht und Perspektive geprüft werden."
    ],
    "tasks": [
      {
        "prompt": "Was ist ein persönlicher Brief aus der untersuchten Zeit?",
        "correct": "Eine schriftliche Quelle.",
        "wrong": "Immer ein Schulbuch.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Warum prüfen wir die Autorenschaft?",
        "correct": "Um Perspektive und Glaubwürdigkeit einzuschätzen.",
        "wrong": "Damit der Text länger wird.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Ist ein heutiges Geschichtsbuch über das Mittelalter meist Quelle oder Darstellung?",
        "correct": "Darstellung.",
        "wrong": "Zeitgenössische Quelle.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Welche Frage gehört zur Quellenkritik?",
        "correct": "Wer schrieb den Text wann und warum?",
        "wrong": "Wie viele Buchstaben hat der Titel?",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Warum vergleichen Historiker mehrere Quellen?",
        "correct": "Um unterschiedliche Perspektiven und Widersprüche zu erkennen.",
        "wrong": "Weil alle Quellen dasselbe sagen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was bedeutet Perspektive?",
        "correct": "Der Standpunkt, aus dem etwas wahrgenommen wird.",
        "wrong": "Eine Jahreszahl.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-hist-industrial",
    "subject": "Geschichte",
    "min": 7,
    "max": 10,
    "title": "Industrialisierung",
    "intro": "Vergleiche Handarbeit in einer Werkstatt mit maschineller Produktion.",
    "facts": [
      "Maschinen und Fabriken veränderten die Produktion.",
      "Viele Menschen zogen in wachsende Städte.",
      "Arbeitsbedingungen und soziale Fragen wurden politische Themen."
    ],
    "tasks": [
      {
        "prompt": "Was kennzeichnet Fabrikproduktion?",
        "correct": "Maschinelle Arbeit und Arbeitsteilung.",
        "wrong": "Nur Heimarbeit.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was bedeutet Urbanisierung?",
        "correct": "Wachstum und Ausbreitung von Städten.",
        "wrong": "Abbau von Städten.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Nenne eine soziale Folge.",
        "correct": "Neue Arbeitergruppen und schwierige Wohnbedingungen.",
        "wrong": "Alle wurden sofort reich.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum entstanden Gewerkschaften?",
        "correct": "Um gemeinsame Interessen von Beschäftigten zu vertreten.",
        "wrong": "Um Maschinen zu verbieten.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Welche Energiequelle war für frühe Dampfmaschinen zentral?",
        "correct": "Wärme aus verbranntem Brennstoff, häufig Kohle.",
        "wrong": "Sonnenlicht allein.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum steigt Produktion durch Arbeitsteilung oft?",
        "correct": "Spezialisierte Arbeitsschritte können schneller werden.",
        "wrong": "Alle machen gleichzeitig alles.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-hist-democracy",
    "subject": "Geschichte",
    "min": 9,
    "max": 13,
    "title": "Demokratischer Wandel in Deutschland",
    "intro": "Vergleiche Monarchie und parlamentarische Republik.",
    "facts": [
      "1918 endete die Monarchie im Deutschen Reich.",
      "1919 trat die Weimarer Reichsverfassung in Kraft.",
      "Das Grundgesetz wurde 1949 verkündet.",
      "Demokratische Institutionen benötigen Schutz und Beteiligung."
    ],
    "tasks": [
      {
        "prompt": "Wann endete die Monarchie im Deutschen Reich?",
        "correct": "1918.",
        "wrong": "1949.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wann trat die Weimarer Reichsverfassung in Kraft?",
        "correct": "1919.",
        "wrong": "1871.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wann wurde das Grundgesetz verkündet?",
        "correct": "1949.",
        "wrong": "1918.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was unterscheidet eine parlamentarische Republik von einer Erbmonarchie?",
        "correct": "Staatliche Ämter beruhen nicht auf Erbfolge; das Parlament trägt die Regierung.",
        "wrong": "Es gibt keine Gesetze.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Warum sind freie Wahlen wichtig?",
        "correct": "Sie ermöglichen politische Teilhabe und Machtwechsel.",
        "wrong": "Sie ersetzen alle Gerichte.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was kann Demokratie gefährden?",
        "correct": "Die Ausschaltung unabhängiger Institutionen und Grundrechte.",
        "wrong": "Freie Debatten allein.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-it-data",
    "subject": "Informatik",
    "min": 5,
    "max": 9,
    "title": "Daten und Tabellen",
    "intro": "Plane eine Tabelle für die Ausleihe von Büchern.",
    "facts": [
      "Daten sind gespeicherte Informationen.",
      "Tabellen bestehen aus Zeilen und Spalten.",
      "Eindeutige IDs helfen Datensätze zu unterscheiden."
    ],
    "tasks": [
      {
        "prompt": "Was kann eine Tabellenzeile darstellen?",
        "correct": "Einen Datensatz.",
        "wrong": "Immer nur eine Überschrift.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was bezeichnet eine Spalte?",
        "correct": "Ein Merkmal, beispielsweise Titel.",
        "wrong": "Die gesamte Datei.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Warum verwenden wir IDs?",
        "correct": "Zur eindeutigen Zuordnung.",
        "wrong": "Zur Verzierung.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was ergibt eine Summe aus 3, 5 und 7?",
        "correct": "15",
        "wrong": "12",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was bedeutet aufsteigend sortieren?",
        "correct": "Vom kleinsten zum größten Wert.",
        "wrong": "Immer zufällig.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum sollten personenbezogene Daten geschützt sein?",
        "correct": "Um Privatsphäre und Rechte zu wahren.",
        "wrong": "Damit Tabellen größer werden.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-it-code",
    "subject": "Informatik",
    "min": 7,
    "max": 13,
    "title": "Variablen, Schleifen und Funktionen",
    "intro": "Entwirf eine Anweisung, die fünfmal Hallo ausgibt.",
    "facts": [
      "Variablen speichern Werte.",
      "Schleifen wiederholen Anweisungen.",
      "Funktionen bündeln wiederverwendbaren Code."
    ],
    "tasks": [
      {
        "prompt": "Was speichert eine Variable?",
        "correct": "Einen Wert.",
        "wrong": "Immer ein Programm.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wie oft läuft eine Schleife mit fünf Wiederholungen?",
        "correct": "Fünfmal.",
        "wrong": "Einmal.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "x = 3, dann x = x + 2: neuer Wert?",
        "correct": "5",
        "wrong": "3",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum verwendet man Funktionen?",
        "correct": "Um Code wiederzuverwenden und zu strukturieren.",
        "wrong": "Damit Code nie ausgeführt wird.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was prüft eine if-Bedingung?",
        "correct": "Ob eine Bedingung wahr ist.",
        "wrong": "Die Bildschirmhelligkeit.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was bedeutet ein Debugging-Schritt?",
        "correct": "Einen Fehler systematisch suchen und untersuchen.",
        "wrong": "Beliebig Code löschen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-bio-body",
    "subject": "Biologie",
    "min": 3,
    "max": 7,
    "title": "Atmung und Blutkreislauf",
    "intro": "Fühle deinen Puls vor und nach leichter Bewegung, wenn das angenehm möglich ist.",
    "facts": [
      "Die Lunge ermöglicht den Gasaustausch.",
      "Das Herz pumpt Blut durch den Körper.",
      "Blut transportiert Sauerstoff und weitere Stoffe."
    ],
    "tasks": [
      {
        "prompt": "Welches Organ pumpt Blut?",
        "correct": "Das Herz.",
        "wrong": "Die Lunge.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wo findet der Gasaustausch in der Lunge vor allem statt?",
        "correct": "In den Lungenbläschen.",
        "wrong": "Im Magen.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Warum steigt der Puls oft bei Bewegung?",
        "correct": "Die Muskeln benötigen mehr Sauerstoff und Nährstoffe.",
        "wrong": "Das Herz hält an.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Welches Gas benötigen Zellen für die aerobe Zellatmung?",
        "correct": "Sauerstoff.",
        "wrong": "Helium.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was transportieren rote Blutkörperchen hauptsächlich?",
        "correct": "Sauerstoff.",
        "wrong": "Knochen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum ist Ausatmen wichtig?",
        "correct": "Es gibt unter anderem Kohlenstoffdioxid ab.",
        "wrong": "Es erzeugt Nahrung.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-bio-eco",
    "subject": "Biologie",
    "min": 5,
    "max": 10,
    "title": "Ökosysteme und Nahrungsketten",
    "intro": "Betrachte eine Wiese mit Gras, Heuschrecken und Vögeln.",
    "facts": [
      "Produzenten stellen organische Stoffe her.",
      "Konsumenten ernähren sich von anderen Lebewesen.",
      "Destruenten bauen organische Reste ab."
    ],
    "tasks": [
      {
        "prompt": "Welche Rolle hat Gras in einer Nahrungskette?",
        "correct": "Produzent.",
        "wrong": "Konsument.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wer frisst in der Beispielkette das Gras?",
        "correct": "Die Heuschrecke.",
        "wrong": "Das Gras selbst.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Aufgabe haben Destruenten?",
        "correct": "Organisches Material abbauen.",
        "wrong": "Sonnenlicht erzeugen.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was kann passieren, wenn eine Art verschwindet?",
        "correct": "Andere Arten und Nahrungsbeziehungen können beeinflusst werden.",
        "wrong": "Nichts kann sich ändern.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was umfasst ein Ökosystem?",
        "correct": "Lebewesen und ihre unbelebte Umwelt.",
        "wrong": "Nur Tiere.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum ist Artenvielfalt wertvoll?",
        "correct": "Sie kann unterschiedliche ökologische Funktionen unterstützen.",
        "wrong": "Alle Arten sind austauschbar.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-chem-mixture",
    "subject": "Chemie",
    "min": 6,
    "max": 10,
    "title": "Reinstoffe und Gemische",
    "intro": "Vergleiche reines Wasser, Salzlösung und Sand in Wasser.",
    "facts": [
      "Reinstoffe besitzen eine bestimmte chemische Zusammensetzung.",
      "Gemische enthalten mehrere Stoffe.",
      "Trennverfahren nutzen unterschiedliche Stoffeigenschaften."
    ],
    "tasks": [
      {
        "prompt": "Ist Salzlösung ein Reinstoff?",
        "correct": "Nein, ein Gemisch.",
        "wrong": "Ja.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wie trennt man Sand von Wasser?",
        "correct": "Filtrieren.",
        "wrong": "Magnetisieren.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Warum lässt sich Salzlösung nicht durch einen normalen Filter trennen?",
        "correct": "Gelöste Teilchen passieren den Filter.",
        "wrong": "Salz ist magnetisch.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was bedeutet homogenes Gemisch?",
        "correct": "Es erscheint einheitlich.",
        "wrong": "Es hat immer sichtbare Schichten.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Ist Luft ein Gemisch?",
        "correct": "Ja, aus verschiedenen Gasen.",
        "wrong": "Nein, nur Sauerstoff.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Welche Stoffeigenschaft wird bei der Destillation genutzt?",
        "correct": "Unterschiedliche Siedetemperaturen.",
        "wrong": "Unterschiedliche Farben allein.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-chem-atoms",
    "subject": "Chemie",
    "min": 8,
    "max": 13,
    "title": "Atome und Periodensystem",
    "intro": "Vergleiche die Elementsymbole H, O und C.",
    "facts": [
      "Atome enthalten einen Kern und eine Elektronenhülle.",
      "Protonen sind positiv, Elektronen negativ geladen.",
      "Die Protonenzahl bestimmt das Element."
    ],
    "tasks": [
      {
        "prompt": "Welches Teilchen ist positiv geladen?",
        "correct": "Proton.",
        "wrong": "Elektron.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was bestimmt die Ordnungszahl?",
        "correct": "Die Protonenzahl.",
        "wrong": "Die Zahl der Neutronen allein.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wofür steht O?",
        "correct": "Sauerstoff.",
        "wrong": "Gold.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Welche Ladung hat ein neutrales Atom insgesamt?",
        "correct": "Null.",
        "wrong": "Positiv.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was ist ein Ion?",
        "correct": "Ein elektrisch geladenes Atom oder Molekül.",
        "wrong": "Ein Atom ohne Kern.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum können Isotope eines Elements unterschiedliche Massen haben?",
        "correct": "Sie unterscheiden sich in der Neutronenzahl.",
        "wrong": "Sie besitzen immer andere Protonenzahlen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-phys-light",
    "subject": "Physik",
    "min": 5,
    "max": 9,
    "title": "Licht und Schatten",
    "intro": "Betrachte einen Schatten unter einer Lampe.",
    "facts": [
      "Licht breitet sich in einem homogenen Medium geradlinig aus.",
      "Ein undurchsichtiger Gegenstand schirmt Licht ab.",
      "Spiegel reflektieren Licht."
    ],
    "tasks": [
      {
        "prompt": "Wie entsteht ein Schatten?",
        "correct": "Ein Gegenstand blockiert Licht.",
        "wrong": "Ein Gegenstand erzeugt Dunkelheit als Stoff.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was geschieht am Spiegel?",
        "correct": "Licht wird reflektiert.",
        "wrong": "Licht wird immer vollständig verschluckt.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Lichtquelle ist natürlich?",
        "correct": "Die Sonne.",
        "wrong": "Eine Taschenlampe.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum ist ein Schatten nicht immer gleich groß?",
        "correct": "Abstände und Lichtquellengröße verändern ihn.",
        "wrong": "Schatten sind immer gleich.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was bedeutet transparent?",
        "correct": "Licht kann hindurchtreten.",
        "wrong": "Licht kann nie hindurchtreten.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was passiert mit dem Schatten, wenn ein Gegenstand näher an eine kleine Lichtquelle rückt?",
        "correct": "Er kann größer werden.",
        "wrong": "Er verschwindet immer.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-phys-electric",
    "subject": "Physik",
    "min": 7,
    "max": 10,
    "title": "Einfache Stromkreise",
    "intro": "Plane einen virtuellen Stromkreis mit Batterie, Lampe und Schalter.",
    "facts": [
      "In einem geschlossenen Stromkreis kann Strom fließen.",
      "Spannung wird in Volt gemessen, Stromstärke in Ampere.",
      "Für einen ohmschen Widerstand gilt U = R · I."
    ],
    "tasks": [
      {
        "prompt": "Wann leuchtet die Lampe im einfachen Stromkreis?",
        "correct": "Bei geschlossenem Stromkreis und geeigneter Versorgung.",
        "wrong": "Bei offenem Schalter.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Einheit der Spannung?",
        "correct": "Volt.",
        "wrong": "Watt.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Einheit der Stromstärke?",
        "correct": "Ampere.",
        "wrong": "Ohm.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Berechne I bei U = 6 V und R = 3 Ω.",
        "correct": "2 A.",
        "wrong": "18 A.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Wozu dient ein Schalter?",
        "correct": "Er öffnet oder schließt einen Stromkreis.",
        "wrong": "Er erzeugt immer Spannung.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Berechne R bei U = 12 V und I = 2 A.",
        "correct": "6 Ω.",
        "wrong": "24 Ω.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-nat-water",
    "subject": "Naturwissenschaften",
    "min": 1,
    "max": 6,
    "title": "Wasserkreislauf",
    "intro": "Verfolge einen Regentropfen gedanklich bis zum Meer.",
    "facts": [
      "Wasser kann verdunsten.",
      "Wasserdampf kann zu Tropfen kondensieren.",
      "Niederschlag gelangt in Gewässer, Boden und Pflanzen."
    ],
    "tasks": [
      {
        "prompt": "Wie heißt der Übergang von flüssigem Wasser zu Wasserdampf?",
        "correct": "Verdunstung.",
        "wrong": "Gefrieren.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was entsteht bei Kondensation?",
        "correct": "Flüssige Wassertröpfchen.",
        "wrong": "Nur trockene Luft.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was treibt den Wasserkreislauf maßgeblich an?",
        "correct": "Sonnenenergie.",
        "wrong": "Straßenverkehr allein.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was ist Niederschlag?",
        "correct": "Regen, Schnee oder anderer fallender Wasseranteil.",
        "wrong": "Nur Nebel am Boden.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Wohin kann Regenwasser versickern?",
        "correct": "In den Boden.",
        "wrong": "Nur in Wolken.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Bei welcher Temperatur gefriert reines Wasser bei Normaldruck ungefähr?",
        "correct": "0 °C.",
        "wrong": "100 °C.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-nat-measure",
    "subject": "Naturwissenschaften",
    "min": 5,
    "max": 9,
    "title": "Messen und fair experimentieren",
    "intro": "Vergleiche das Wachstum zweier Pflanzen unter verschiedenen Lichtbedingungen.",
    "facts": [
      "Eine Hypothese ist eine prüfbare Vermutung.",
      "Bei einem fairen Vergleich wird möglichst nur ein Einfluss verändert.",
      "Messwerte benötigen Einheit und nachvollziehbare Dokumentation."
    ],
    "tasks": [
      {
        "prompt": "Was ist eine Hypothese?",
        "correct": "Eine prüfbare Vermutung.",
        "wrong": "Eine immer bewiesene Tatsache.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Warum halten wir andere Bedingungen gleich?",
        "correct": "Um den Einfluss einer veränderten Bedingung zu untersuchen.",
        "wrong": "Damit alle Ergebnisse identisch sind.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Einheit passt zur Pflanzenhöhe?",
        "correct": "Zentimeter.",
        "wrong": "Liter pro Stunde.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum wiederholt man Messungen?",
        "correct": "Um Zufallsschwankungen besser zu erkennen.",
        "wrong": "Damit die erste Messung verschwinden kann.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was gehört in die Beobachtung?",
        "correct": "Tatsächlich gemessene Werte.",
        "wrong": "Nur die erhoffte Antwort.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was ist ein fairer Vergleich beim Lichtversuch?",
        "correct": "Gleiche Pflanzenart, Wasser und Erde, unterschiedliches Licht.",
        "wrong": "Alle Bedingungen gleichzeitig ändern.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-pol-rules",
    "subject": "Politik",
    "min": 3,
    "max": 7,
    "title": "Klassenrat und Mitbestimmung",
    "intro": "Die Klasse möchte neue Pausenregeln beschließen.",
    "facts": [
      "Mitbestimmung ermöglicht Beteiligung.",
      "Eine Abstimmung braucht klare Optionen.",
      "Minderheitenrechte und faire Regeln sind auch bei Mehrheitsentscheidungen wichtig."
    ],
    "tasks": [
      {
        "prompt": "Wozu dient ein Klassenrat?",
        "correct": "Gemeinsame Anliegen zu besprechen und Entscheidungen vorzubereiten.",
        "wrong": "Eine Person entscheidet alles.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was ist eine Mehrheit bei zehn Stimmen und sechs Ja-Stimmen?",
        "correct": "Sechs Ja-Stimmen.",
        "wrong": "Vier Nein-Stimmen.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Warum sollen alle zu Wort kommen können?",
        "correct": "Damit unterschiedliche Anliegen gehört werden.",
        "wrong": "Damit nur die Lautesten entscheiden.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was bedeutet Kompromiss?",
        "correct": "Eine Lösung, bei der Beteiligte aufeinander zugehen.",
        "wrong": "Jede Seite bekommt zwingend alles.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Darf eine Mehrheit Grundrechte beliebig abschaffen?",
        "correct": "Nein.",
        "wrong": "Ja, immer.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Wie hält man einen Beschluss nachvollziehbar fest?",
        "correct": "In einem Protokoll.",
        "wrong": "Gar nicht.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-pol-state",
    "subject": "Politik",
    "min": 8,
    "max": 13,
    "title": "Gewaltenteilung und Grundrechte",
    "intro": "Untersuche, warum Gesetze, Regierung und Gerichte unterschiedliche Aufgaben haben.",
    "facts": [
      "Die Legislative beschließt Gesetze.",
      "Die Exekutive führt Gesetze aus.",
      "Die Judikative spricht unabhängig Recht.",
      "Grundrechte schützen Menschen gegenüber staatlicher Macht."
    ],
    "tasks": [
      {
        "prompt": "Welche Gewalt beschließt Gesetze?",
        "correct": "Legislative.",
        "wrong": "Judikative.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Welche Gewalt führt Gesetze aus?",
        "correct": "Exekutive.",
        "wrong": "Legislative.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Gewalt spricht Recht?",
        "correct": "Judikative.",
        "wrong": "Exekutive.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum dient Gewaltenteilung der Kontrolle?",
        "correct": "Macht wird verteilt und gegenseitig begrenzt.",
        "wrong": "Alle Macht liegt bei einer Stelle.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was schützt die Meinungsfreiheit grundsätzlich?",
        "correct": "Das Äußern von Meinungen innerhalb rechtlicher Grenzen.",
        "wrong": "Jede Handlung ohne Grenzen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum sind unabhängige Gerichte wichtig?",
        "correct": "Sie können ohne politische Weisung Recht anwenden.",
        "wrong": "Sie entscheiden immer nach Beliebtheit.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-art-colour",
    "subject": "Kunst",
    "min": 1,
    "max": 6,
    "title": "Farbkreis und Farbwirkung",
    "intro": "Gestalte zwei kleine Bilder, eines mit warmen, eines mit kühlen Farben.",
    "facts": [
      "Im klassischen Malfarbkreis werden Rot, Gelb und Blau als Grundfarben verwendet.",
      "Farben können Kontraste bilden.",
      "Farbwirkungen hängen auch vom Kontext ab."
    ],
    "tasks": [
      {
        "prompt": "Welche Farbe gilt häufig als warm?",
        "correct": "Orange.",
        "wrong": "Blau.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Welche Farbe entsteht häufig aus Gelb und Blau beim Mischen von Malfarben?",
        "correct": "Grün.",
        "wrong": "Rot.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was bedeutet Farbkontrast?",
        "correct": "Ein wahrnehmbarer Unterschied zwischen Farben.",
        "wrong": "Alle Farben sind gleich.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Welche Farbe wird häufig als kühl empfunden?",
        "correct": "Blau.",
        "wrong": "Orange.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Warum kann dieselbe Farbe unterschiedlich wirken?",
        "correct": "Umgebung und Licht beeinflussen ihre Wirkung.",
        "wrong": "Farben haben immer dieselbe Wirkung.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was ist ein sinnvoller Arbeitsauftrag?",
        "correct": "Zwei Farbstimmungen mit unterschiedlichen Paletten gestalten.",
        "wrong": "Nur dieselbe Farbe verwenden und nie vergleichen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-art-perspective",
    "subject": "Kunst",
    "min": 6,
    "max": 13,
    "title": "Raum und Zentralperspektive",
    "intro": "Zeichne einen Flur mit einem Fluchtpunkt.",
    "facts": [
      "In der Zentralperspektive laufen parallele Tiefenlinien auf einen Fluchtpunkt zu.",
      "Der Horizont entspricht der Augenhöhe.",
      "Entfernte Gegenstände erscheinen bei gleicher Größe kleiner."
    ],
    "tasks": [
      {
        "prompt": "Was ist ein Fluchtpunkt?",
        "correct": "Der scheinbare Treffpunkt paralleler Tiefenlinien.",
        "wrong": "Eine beliebige Ecke.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was zeigt der Horizont in der Perspektivzeichnung?",
        "correct": "Die Augenhöhe.",
        "wrong": "Die Länge des Stifts.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wie erscheinen gleich große Gegenstände in größerer Entfernung?",
        "correct": "Kleiner.",
        "wrong": "Immer größer.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Welche Linien laufen in der Einpunktperspektive zum Fluchtpunkt?",
        "correct": "Tiefenlinien.",
        "wrong": "Alle senkrechten Linien.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Wie erzeugt Überdeckung räumliche Wirkung?",
        "correct": "Ein Gegenstand verdeckt einen Teil eines anderen.",
        "wrong": "Alle Gegenstände liegen auf einer Linie.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was sollte bei einer Flurzeichnung geprüft werden?",
        "correct": "Ob die Tiefenlinien am gemeinsamen Fluchtpunkt zusammenlaufen.",
        "wrong": "Ob jede Linie dieselbe Länge hat.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-music-note",
    "subject": "Musik",
    "min": 3,
    "max": 8,
    "title": "Notenwerte und Rhythmus",
    "intro": "Klatsche vier gleichmäßige Schläge und danach zwei Achtel pro Schlag.",
    "facts": [
      "Eine Viertelnote dauert bei gleichem Tempo halb so lang wie eine halbe Note.",
      "Zwei Achtel entsprechen einer Viertelnote.",
      "Pausen haben ebenfalls Zeitwerte."
    ],
    "tasks": [
      {
        "prompt": "Wie viele Achtel entsprechen einer Viertel?",
        "correct": "Zwei.",
        "wrong": "Vier.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Wie viele Viertel entsprechen einer halben Note?",
        "correct": "Zwei.",
        "wrong": "Drei.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wie viele Viertel ergeben eine ganze Note?",
        "correct": "Vier.",
        "wrong": "Zwei.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was gibt eine Pause an?",
        "correct": "Eine Dauer ohne gespielten Ton.",
        "wrong": "Die Tonhöhe.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Wie viele Achtel passen in einen 4/4-Takt?",
        "correct": "Acht.",
        "wrong": "Vier.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was bleibt bei schnellerem Tempo gleich?",
        "correct": "Das Verhältnis der Notenwerte zueinander.",
        "wrong": "Die absolute Dauer in Sekunden.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-music-form",
    "subject": "Musik",
    "min": 7,
    "max": 13,
    "title": "Liedform und musikalische Gestaltung",
    "intro": "Vergleiche Strophe und Refrain eines selbst erfundenen Lieds.",
    "facts": [
      "Eine Strophe kann wechselnden Text haben.",
      "Ein Refrain kehrt oft mit wiedererkennbarem Text und Melodie zurück.",
      "Kontraste entstehen durch Tempo, Dynamik, Klangfarbe oder Rhythmus."
    ],
    "tasks": [
      {
        "prompt": "Was kennzeichnet häufig einen Refrain?",
        "correct": "Er kehrt wieder.",
        "wrong": "Er kommt immer nur einmal.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was kann sich zwischen Strophen ändern?",
        "correct": "Der Text.",
        "wrong": "Niemals etwas.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was bedeutet Dynamik?",
        "correct": "Gestaltung der Lautstärke.",
        "wrong": "Nur Tonhöhe.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was ist ein musikalisches Motiv?",
        "correct": "Ein kurzer wiedererkennbarer musikalischer Gedanke.",
        "wrong": "Ein vollständiges Konzert.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Wie nennt man allmählich leiser werden?",
        "correct": "Decrescendo oder Diminuendo.",
        "wrong": "Crescendo.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum kann Kontrast spannend sein?",
        "correct": "Er hebt Abschnitte voneinander ab.",
        "wrong": "Er macht alle Abschnitte gleich.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-sport-coord",
    "subject": "Sport",
    "min": 1,
    "max": 6,
    "title": "Koordination und Bewegung",
    "intro": "Plane einen sicheren Bewegungsparcours mit Balancieren und Zielwerfen.",
    "facts": [
      "Koordination hilft, Bewegungen gezielt zu steuern.",
      "Übungen können in unterschiedlichen Schwierigkeitsstufen angeboten werden.",
      "Abstand und klare Regeln unterstützen Sicherheit."
    ],
    "tasks": [
      {
        "prompt": "Welche Fähigkeit trainiert Balancieren?",
        "correct": "Gleichgewicht.",
        "wrong": "Nur Auswendiglernen.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Warum sind freie Laufwege wichtig?",
        "correct": "Um Zusammenstöße zu vermeiden.",
        "wrong": "Damit mehr Hindernisse entstehen.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wie lässt sich Zielwerfen vereinfachen?",
        "correct": "Mit größerem Ziel oder kürzerem Abstand.",
        "wrong": "Mit geschlossenem Auge und Hindernissen.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was ist eine sinnvolle Regel beim Parcours?",
        "correct": "Warten, bis die Station frei ist.",
        "wrong": "Alle starten gleichzeitig auf engem Raum.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Warum wärmt man sich auf?",
        "correct": "Um den Körper auf die Belastung vorzubereiten.",
        "wrong": "Um Schmerzen zu ignorieren.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was hilft beim Lernen einer Bewegung?",
        "correct": "Üben mit passenden Rückmeldungen.",
        "wrong": "Immer sofort die schwierigste Variante.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-sport-train",
    "subject": "Sport",
    "min": 7,
    "max": 13,
    "title": "Ausdauer und Trainingsplanung",
    "intro": "Plane eine lockere Ausdauereinheit mit Aufwärmen und Abschluss.",
    "facts": [
      "Ausdauer beschreibt die Fähigkeit, Belastungen länger durchzuhalten.",
      "Belastung und Erholung gehören zusammen.",
      "Training sollte schrittweise und passend zum eigenen Zustand gesteigert werden."
    ],
    "tasks": [
      {
        "prompt": "Was ist ein Ausdauerbeispiel?",
        "correct": "Gleichmäßiges Radfahren.",
        "wrong": "Ein einzelner Sprung.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Warum ist Erholung wichtig?",
        "correct": "Sie unterstützt Anpassung und Regeneration.",
        "wrong": "Sie verhindert jede Anpassung.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was bedeutet Belastungssteuerung?",
        "correct": "Intensität, Dauer und Erholung passend wählen.",
        "wrong": "Immer maximal belasten.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was ist eine mögliche einfache Intensitätskontrolle?",
        "correct": "Der Sprechtest bei moderater Bewegung.",
        "wrong": "Nur die Farbe der Schuhe.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was tun bei plötzlichem stechendem Schmerz?",
        "correct": "Übung beenden und Beschwerden abklären lassen.",
        "wrong": "Unbedingt weitertrainieren.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Warum Trainingsziele dokumentieren?",
        "correct": "Um Fortschritt und Belastung nachvollziehbar zu machen.",
        "wrong": "Damit jede Einheit gleich sein muss.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-rel-fest",
    "subject": "Religion",
    "min": 1,
    "max": 6,
    "title": "Religiöse Feste und Vielfalt",
    "intro": "Sammelt Beispiele für Feste unterschiedlicher Traditionen, ohne persönliche Zugehörigkeit abzufragen.",
    "facts": [
      "Feste können Erinnerung, Gemeinschaft und Glauben ausdrücken.",
      "Traditionen unterscheiden sich auch innerhalb von Religionen.",
      "Andere Überzeugungen sollen respektiert werden."
    ],
    "tasks": [
      {
        "prompt": "Welches Fest erinnert im Christentum an die Geburt Jesu?",
        "correct": "Weihnachten.",
        "wrong": "Pessach.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Welches jüdische Fest erinnert an den Auszug aus Ägypten?",
        "correct": "Pessach.",
        "wrong": "Ostern.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Wie heißt das islamische Fest am Ende des Ramadan?",
        "correct": "Fest des Fastenbrechens, Eid al-Fitr.",
        "wrong": "Weihnachten.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum können Bräuche innerhalb einer Religion variieren?",
        "correct": "Familien, Regionen und Traditionen unterscheiden sich.",
        "wrong": "Alle Menschen feiern exakt gleich.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was ist eine respektvolle Frage?",
        "correct": "Wie wird dieses Fest in eurer Tradition gefeiert?",
        "wrong": "Warum seid ihr alle gleich?",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Müssen alle Menschen religiöse Feste feiern?",
        "correct": "Nein.",
        "wrong": "Ja.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-rel-ethic",
    "subject": "Religion",
    "min": 7,
    "max": 13,
    "title": "Goldene Regel und Verantwortung",
    "intro": "Eine Person wird in einer Gruppe ausgeschlossen. Diskutiert faire Reaktionen.",
    "facts": [
      "Viele religiöse und philosophische Traditionen kennen Formen der Goldenen Regel.",
      "Mitgefühl und Verantwortung können Handlungen leiten.",
      "Die Würde anderer ist auch bei Konflikten zu achten."
    ],
    "tasks": [
      {
        "prompt": "Was ist eine verbreitete Form der Goldenen Regel?",
        "correct": "Behandle andere so, wie du selbst behandelt werden möchtest.",
        "wrong": "Andere sind unwichtig.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Was bedeutet Mitgefühl?",
        "correct": "Die Lage und Gefühle anderer berücksichtigen.",
        "wrong": "Immer die gleiche Meinung haben.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was wäre eine faire Reaktion auf Ausgrenzung?",
        "correct": "Die Person einbeziehen und das Problem ansprechen.",
        "wrong": "Die Ausgrenzung verstärken.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Warum reicht die eigene Vorliebe nicht immer als Maßstab?",
        "correct": "Andere Menschen können andere Bedürfnisse haben.",
        "wrong": "Alle Menschen haben dieselben Bedürfnisse.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was heißt Verantwortung übernehmen?",
        "correct": "Für eigene Entscheidungen und Folgen einstehen.",
        "wrong": "Jede Verantwortung abgeben.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Wie kann man unterschiedliche Überzeugungen besprechen?",
        "correct": "Mit begründeten Aussagen und respektvollem Zuhören.",
        "wrong": "Mit persönlichen Angriffen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-phil-fair",
    "subject": "Philosophie",
    "min": 3,
    "max": 7,
    "title": "Gerechtigkeit und Fairness",
    "intro": "Drei Kinder teilen zwölf Stifte; eines benötigt mehr für ein gemeinsames Plakat.",
    "facts": [
      "Gleichheit bedeutet gleiche Verteilung oder Behandlung.",
      "Gerechtigkeit kann auch unterschiedliche Bedürfnisse berücksichtigen.",
      "Begründungen helfen, Entscheidungen kritisch zu prüfen."
    ],
    "tasks": [
      {
        "prompt": "Wie viele Stifte bekommt jedes Kind bei gleicher Teilung?",
        "correct": "Vier.",
        "wrong": "Sechs.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Kann eine ungleiche Verteilung gerecht sein?",
        "correct": "Ja, wenn relevante Gründe wie Bedarf sie rechtfertigen.",
        "wrong": "Nein, niemals.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Was unterscheidet Meinung und Begründung?",
        "correct": "Eine Begründung nennt Gründe für eine Meinung.",
        "wrong": "Es gibt keinen Unterschied.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was sollte bei einer Streitfrage zuerst geklärt werden?",
        "correct": "Welche Anliegen und Gründe die Beteiligten haben.",
        "wrong": "Wer am lautesten spricht.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Was bedeutet fair zuhören?",
        "correct": "Andere ausreden lassen und Argumente prüfen.",
        "wrong": "Nur der eigenen Meinung zuhören.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Nenne ein mögliches Gerechtigkeitskriterium.",
        "correct": "Gleiche Rechte oder nachvollziehbarer Bedarf.",
        "wrong": "Beliebtheit allein.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  },
  {
    "id": "mat29-phil-knowledge",
    "subject": "Philosophie",
    "min": 8,
    "max": 13,
    "title": "Wissen, Meinung und Argumente",
    "intro": "Eine Person behauptet, morgen werde die Schule ausfallen. Welche Gründe wären überzeugend?",
    "facts": [
      "Eine Behauptung kann wahr oder falsch sein.",
      "Argumente enthalten Gründe für eine Schlussfolgerung.",
      "Quellen und Gegenargumente helfen bei der Prüfung von Wissen."
    ],
    "tasks": [
      {
        "prompt": "Was unterscheidet eine Behauptung von einem Argument?",
        "correct": "Ein Argument enthält Gründe für eine Schlussfolgerung.",
        "wrong": "Eine Behauptung ist immer wahr.",
        "points": 2,
        "type": "text",
        "difficulty": 0.25
      },
      {
        "prompt": "Ist eine häufig wiederholte Aussage automatisch wahr?",
        "correct": "Nein.",
        "wrong": "Ja.",
        "points": 2,
        "type": "text",
        "difficulty": 0.35
      },
      {
        "prompt": "Welche Quelle wäre für einen Schulausfall besonders relevant?",
        "correct": "Eine verifizierte Mitteilung der Schule.",
        "wrong": "Ein unbestätigtes Gerücht.",
        "points": 4,
        "type": "text",
        "difficulty": 0.45
      },
      {
        "prompt": "Was bedeutet ein Gegenargument?",
        "correct": "Ein Grund gegen eine Behauptung oder Schlussfolgerung.",
        "wrong": "Ein persönlicher Angriff.",
        "points": 4,
        "type": "text",
        "difficulty": 0.55
      },
      {
        "prompt": "Warum ist Selbstkorrektur wichtig?",
        "correct": "Neue gute Gründe können eine frühere Ansicht verändern.",
        "wrong": "Man darf nie seine Meinung ändern.",
        "points": 5,
        "type": "text",
        "difficulty": 0.65
      },
      {
        "prompt": "Was ist ein Zirkelschluss?",
        "correct": "Die Begründung setzt die zu beweisende Aussage voraus.",
        "wrong": "Eine Begründung mit unabhängigen Belegen.",
        "points": 5,
        "type": "text",
        "difficulty": 0.75
      }
    ]
  }
];
function plan(m){return [{minutes:5,title:'Einstieg',text:m.intro},{minutes:10,title:'Erarbeitung',text:m.facts.join(' ')},{minutes:10,title:'Unterrichtsgespräch',text:'Fragen 1 und 2 stellen, Antworten besprechen und typische Fehler erläutern.'},{minutes:15,title:'Übung',text:'Arbeitsblatt ausgeben und individuell unterstützen.'},{minutes:5,title:'Sicherung',text:'Lösungen gemeinsam vergleichen; Hausaufgaben ankündigen.'}];}for(const m of modules){m.plan=plan(m);m.objectives=['Die Lernenden können die Kernbegriffe des Themas erklären.','Die Lernenden können die Aufgaben 3 und 4 nachvollziehbar lösen und typische Fehler korrigieren.'];m.support='Kernbegriffe an der Tafel belassen, Aufgabe vorlesen oder in Teilschritte zerlegen; zusätzliche Bearbeitungszeit ermöglichen.';m.extension='Eine eigene Transferaufgabe mit Musterlösung erstellen und begründen.';}
const kinds=['Arbeitsblatt','Hausaufgaben','Klassenarbeit','Präsentation'];const specs={'Arbeitsblatt':{idx:[2,3,4],minutes:15,format:'Einzelarbeit'},'Hausaufgaben':{idx:[4,5],minutes:10,format:'Einzelarbeit'},'Klassenarbeit':{idx:[0,1,2,3,4,5],minutes:30,format:'Einzelarbeit'},'Präsentation':{idx:[1,3,5],minutes:15,format:'Gruppenarbeit'}};
function list(subject,grade){return modules.filter(m=>(!subject||m.subject===subject)&&(!grade||grade>=m.min&&grade<=m.max));}
function prepare(s,id,kind){const m=modules.find(x=>x.id===id),spec=specs[kind];if(!m||!spec)throw Error('Material nicht gefunden.');if(s.config.subject!==m.subject||s.config.grade<m.min||s.config.grade>m.max)throw Error('Material passt nicht zum aktuellen Fach oder zur Stufe.');return E.createWork(s,{title:kind+': '+m.title,kind,minutes:spec.minutes,format:spec.format,tasks:spec.idx.map(i=>({...m.tasks[i]}))});}
function printable(m,kind,answers=false){const spec=specs[kind];if(!spec)return '';return [m.title,kind+' | Klasse '+m.min+'–'+m.max+' | '+spec.minutes+' Minuten','Name: ________________________   Datum: __________','',...spec.idx.map((i,n)=>{let t=m.tasks[i];return (n+1)+'. '+t.prompt+' ('+t.points+' P.)'+(answers?'\nLösung: '+t.correct+'\nTypischer Fehler: '+t.wrong:'\n________________________________________________');}),'','Gesamt: '+spec.idx.reduce((a,i)=>a+m.tasks[i].points,0)+' Punkte'].join('\n');}
E.modules.push(...modules);root.SchoolMaterials29={modules,kinds,list,prepare,printable};})(typeof window==='undefined'?globalThis:window);
