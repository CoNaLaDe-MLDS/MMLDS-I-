# MMLDSI Starter Kit

> **Objective**: Move from monolithic MLDSI (a single TXT file) to **Modular MLDSI (MMLDSI)**:  
> versioned modules, profiles, staged prompting (Rule Decks), module-scoped validators, and a reproducible directory structure.

## Directory Structure

```
mmldsi_starter_kit/
├─ README.md
├─ docs/
│  ├─ methodology.md
│  ├─ guidelines.md
│  └─ schema_overview.md
├─ schemas/
│  ├─ scene_schema.json
│  └─ module_manifest.schema.json
├─ modules/                  # individual, versioned modules (JSON manifests)
├─ profiles/                 # Profiles = compositions of compatible modules
├─ rule_decks/               # condensed rule decks (Stage 1 in staging)
├─ scenarios/                # scenario descriptions (natural language)
├─ examples/                 # example inputs/outputs
├─ tools/                    # Prompt Composer, validator, helper scripts
├─ validators/               # (optional) externalized checks
├─ tests/                    # test data
└─ ci/                       # optional CI/pre-commit configuration
```

## Quickstart

1) **Open/modify a profile**: `profiles/VR_Scene_v2_2025.profile.json`  
2) **Generate a rule deck** (Stage 1):  
   ```bash
   python tools/prompt_composer.py --profile profiles/VR_Scene_v2_2025.profile.json --out rule_decks/VR_Scene_v2_2025.deck.txt
   ```
3) **LLM call (Stage 2)** outside this repo: provide the scenario + rule deck in the prompt → the LLM produces an artifact (JSON).  
4) **Validate**:  
   ```bash
   python tools/validate.py --input examples/test_valid_minimal.json
   ```

## Why this structure?

- **Modules** encapsulate types, relations, rules, and validators—with `provides`/`requires` for dependencies.  
- **Profiles** combine modules for concrete tool/standard versions (e.g., Unity 2022 LTS).  
- **Rule Decks** reduce context churn and create inspection points.  
- The **Gatekeeper** (validator) checks syntactic & semantic correctness **before** importing into the target tool.

## Notes

- This starter layout is **LLM/tool-agnostic** and can be extended to new domains.  
- The **schemas** define the target structure and the module manifests.  
- The **validators** here are lightweight (no external dependencies)—in practice, you can add JSON Schema plus domain-specific checks.
