# Methodology (MLDSI → MMLDSI)

**Von MLDSI (monolithisch)** zu **MMLDSI (modular, versioniert, validiert, staged prompting)**.

## Kernelemente

- **Module**: JSON-Manifeste mit `moduleId`, `version`, `provides`, `requires`, `interfaces`, optional `rules`, `validators`, `guards`.
- **Profile**: Menge kompatibler Module + optionale Guards. 
- **Kanonische Ordnung**: Basistypen → Relationen → Regeln → Beispiele → aktive Guards.
- **Staged Prompting**: 
  - **Stufe 1**: Profil → kondensiertes Regeldeck (cachebar). 
  - **Stufe 2**: Szenario + Regeldeck → Artefakt.
- **Gatekeeper/Validator**: Syntaktik + Domänen-Semantik vor Tool-Import.

## Metriken (optional)

- **ReuseRatio**: Anteil wiederverwendeter Module zwischen Versionen.  
- **AdaptCost**: Lokalisierte Änderungen (neue/entfernte Module + Regel-Diffs).  
- **t_valid**: Zeit bis erstes valides Artefakt.

