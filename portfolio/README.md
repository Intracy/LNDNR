# Portfolio-Website

Hier entsteht die eigentliche Website von LNDNR.studio. Die Technik (zum Beispiel React mit Vite oder Astro) ist noch offen, bereit liegt nur die Marken-Grundlage.

```
portfolio/
├── public/             wird unverändert ausgeliefert
│   ├── favicon.svg, favicon.ico
│   ├── logo/           Wortmarke, gestapelte Fassung und Symbol als SVG
│   └── schriften/      Space Grotesk 300, 400, 500, 700 und Space Mono 400
└── src/
    └── styles/
        └── lndnr.css   Schriften und Farben der Marke als CSS-Variablen
```

Der Aufbau mit `public/` und `src/` passt zu Vite, Astro und Next.js. Beim Anlegen des Projekts in diesem Ordner kommen `package.json` und die Seiten dazu, der Rest bleibt, wo er ist.

## Aus der Coming-Soon-Seite wiederverwendbar

- Logo-Animation: `../coming-soon/src/seite.html` zusammen mit `../coming-soon/src/logo.json`
- Unscharfer Hintergrund mit Punktraster
- Imprint und Datenschutzerklärung. Sie beschreibt eine Seite ohne Cookies und Tracking und muss angepasst werden, sobald das Portfolio mehr einbindet.

Regeln zu Logo, Farben und Schrift: [LNDNR-CI](https://github.com/Intracy/LNDNR-CI)
