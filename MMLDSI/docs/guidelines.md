# Guidelines (Converter/Generator)

- **Alle Elemente erhalten** (IDs, Positionen, Rotationen, Dimensionen ... dürfen **nicht** verändert werden).
- **objectGroups** bilden (sinnvolle Gruppierung) und **group**-Feld befüllen.
- **specification** schreiben: Mehrere, längere Sätze – nur **visuelle** Beschreibung, **keine** Koordinaten/Relationen.
- Gleiche **objectType** → identische **Spezifikationsvorlage**.
- **Nur** das gültige JSON-Schema verwenden; Konvertiere abweichende Strukturen ins Zielschema.
- **Nur JSON zurückgeben**, keine Kommentare/Erklärungen.
