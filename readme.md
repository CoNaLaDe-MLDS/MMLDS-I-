# README

This repository demonstrates the use of **MLDS (Meta-Language-defined Structures)** across various domains such as Automotive and Virtual Reality (VR). By providing concrete Meta-Language instructions and corresponding example files, it illustrates the principles and benefits of MLDS instructions.

---

## Repository Structure
```
CoNaLaDe_MLDS
├── Evaluation 
├── Meta-Language instructions 
│  ├── automotive
│  │  └── AutomotiveSecurityMLDSInstructions
│  └── virtualReality 
│     └── VirtualRealityMLDSInstructions
├── MLDS output examples
│  ├── automotive
│  │  └── Example 1-4
│  └── virtualReality
│     ├── Example 1-4
│     └── reproduceExamples
│        ├── architect
│        └── reproduceExamples
└── MMLDSI
   ├── README.md
   ├── docs/
   │ ├── methodology.md
   │ ├── guidelines.md
   │ └── schema_overview.md
   ├── schemas/
   │ ├── scene_schema.json
   │ └── module_manifest.schema.json
   ├── modules/
   │ ├── vr.scene.core.json
   │ ├── vr.environment.core.json
   │ ├── vr.environment.lighting.json
   │ ├── vr.spatial.coordinates.json
   │ ├── vr.spatial.relativePositioning.json
   │ ├── vr.scene.children.json
   │ ├── vr.scene.grouping.json
   │ ├── vr.asset.specification.json
   │ ├── vr.converter.core.json
   │ ├── vr.validation.syntax.json
   │ ├── vr.validation.semantic.json
   │ └── vr.platform.unity.2022LTS.json
   ├── profiles/
   │ └── VR_Scene_v2_2025.profile.json
   ├── rule_decks/
   │ └── VR_Scene_v2_2025.deck.txt
   ├── scenarios/
   │ └── example_szenario.txt
   ├── examples/
   │ └── test_valid_minimal.json
   ├── tools/
   │ ├── prompt_composer.py
   │ └── validate.py
   ├── validators/
   ├── tests/
   └── ci/
```

### Directory Details

1. **Evaluation**

2. **Meta-Language instructions/**
   - **automotive/**: MLDS instructions for the automotive domain (e.g., security modeling, ECUs, attack vectors).
   - **virtualReality/**: MLDS instructions for the VR domain (e.g., placing objects in 3D environments, spatial relationships).

3. **MLDS output examples/**
   - **automotive/**: Sample MLDS outputs based on the Meta-Language instructions for Automotive.
   - **virtualReality/**: MLDS example outputs for Virtual Reality.
     - **reproduceExamples/**:
       - `architect.txt` and `reproduceExamples.txt` show how to combine natural language descriptions with MLDS instructions (VR-focused). The same principle can be applied to the Automotive domain as well.

4. **mmldsi/** (Modular MLDSI – modules, profiles, staged prompting, validators)
   - **What it is:** A modular version of the MLDS approach. Instead of a single large instruction file, the language and rules are split into **versioned modules** and combined through **profiles**. A **staged prompting** flow condenses all active rules into a **Rule Deck** (Stage 1), which you then use with your scenario (Stage 2). A lightweight **Gatekeeper** validates the generated JSON before tool import.
   - **Why it matters:** Easier maintenance, better reuse between versions/tools, and cleaner validation close to the semantics that introduce constraints.
   - **Where to start:** See `mmldsi/README.md` and `mmldsi/docs/methodology.md` for the method, `mmldsi/profiles/VR_Scene_v2_2025.profile.json` for the VR profile, and `mmldsi/tools/` for supporting scripts.

---

## What is MLDS?

MLDS (Meta-Language-defined Structures) enables the creation of **formal, machine-readable structures** from natural language descriptions. The basic workflow:

1. **Define the Meta-Language**  
   - For each domain (e.g., Automotive, Virtual Reality), specify which objects, attributes, and relationships are allowed.

2. **Write a Natural Language Description**  
   - VR example: “Create a training room with 20 desks.”  
   - Automotive example: “An ECU with an unsecured Wi-Fi module and potential attack vectors.”

3. **LLM-Driven Generation**  
   - A Large Language Model (LLM) processes the Meta-Language instructions along with your natural language description.  
   - It produces an MLDS file (e.g., JSON) that **exactly** matches the specified structure.

4. **Further Processing**  
   - The MLDS file can be directly imported into a relevant tool (e.g., Unity for VR scenes or a security modeling tool in Automotive).  
   - Additional adjustments can be made in the tool if needed.

---
# Modular MMLDSI Workflow (under `mmldsi/`)

> **Two-stage approach** for reproducibility and lower prompt context churn.

### Stage 1 — Build a Rule Deck from a Profile
Profiles define *which modules* (types, relations, rules, validators) are active for a given tool/version (e.g., Unity 2022 LTS).

```bash
cd mmldsi
python tools/prompt_composer.py \
  --profile profiles/VR_Scene_v2_2025.profile.json \
  --out rule_decks/VR_Scene_v2_2025.deck.txt
```
This produces a condensed Rule Deck that contains all relevant type definitions, relations, converter rules, and validator hints in a canonical order.

Stage 2 — Generate an Artifact from Scenario + Rule Deck
Use your scenario (e.g., scenarios/example_szenario.txt) together with the Rule Deck (rule_decks/VR_Scene_v2_2025.deck.txt) in your LLM prompt to generate a JSON artifact that conforms to schemas/scene_schema.json.

Gatekeeper — Validate Before Import
Run a lightweight validator to check syntax and domain semantics (required fields, positive dimensions, unique IDs, group consistency, existence of referenceObject, no coordinates/relations inside specification):

```bash
python tools/validate.py --input examples/test_valid_minimal.json
```
The converter guidelines (e.g., “values must stay the same”, “create objectGroups”, “only JSON output”, “visual-only specification without coordinates/relations”) are preserved under mmldsi/docs/guidelines.md and originate from your original TXT instruction. 




---

## How to Reproduce the Examples

### Virtual Reality (classic MLDS path)

#### 1. Review the VR MLDS Instructions
Found in  
`Meta-Language instructions/virtualReality/`  
These define valid objects, properties, and relationships.

#### 2. Check Out Example Outputs
Located in  
`MLDS output examples/virtualReality/`

In the `reproduceExamples/` subfolder, you will find:
- `architect.txt`
- `reproduceExamples.txt`

These illustrate how a natural language description can be combined with VR-specific Meta-Language instructions to produce a structured MLDS output.

#### 3. Create Your Own VR Scenario
For example:  
> “A room with 10 desks and 10 chairs.”

Prompt your chosen LLM (e.g., GPT-4) with both your scenario and the MLDS instructions.  
The model will generate a structured MLDS output (such as JSON).

#### 4. Import and Refine
This MLDS output can be loaded into a Unity project so that the objects (like desks and chairs) appear automatically as placeholders or finished assets.  
If needed, add more objects or modify parameters after import.

---

### Virtual Reality (modular MMLDSI path)

#### 1. Open the VR Profile
`mmldsi/profiles/VR_Scene_v2_2025.profile.json`  
Adjust modules/guards if needed (e.g., engine version variants).

#### 2. Build Rule Deck (Stage 1)
```bash
python mmldsi/tools/prompt_composer.py \
  --profile mmldsi/profiles/VR_Scene_v2_2025.profile.json \
  --out mmldsi/rule_decks/VR_Scene_v2_2025.deck.txt
```

#### 3. Generate JSON (Stage 2)
Combine your scenario with the Rule Deck in the LLM prompt to produce a JSON artifact conforming to  
`mmldsi/schemas/scene_schema.json`.

#### 4. Validate & Import
```bash
python mmldsi/tools/validate.py --input mmldsi/examples/test_valid_minimal.json
```
Import into your VR toolchain (e.g., Unity), then refine if needed.

---

### Automotive

#### 1. MLDS Instructions for Automotive
See  
`Meta-Language instructions/automotive/`

#### 2. Check the Automotive Examples
In  
`MLDS output examples/automotive/`  
you’ll find sample MLDS outputs (e.g., describing attack scenarios or security requirements).

#### 3. Formulate an Automotive Scenario
For instance:  
> “An ECU with an unsecured wireless module, vulnerable to man-in-the-middle attacks.”

Combine this description with the Automotive MLDS instructions in a prompt, and the LLM will return a formal MLDS structure.

#### 4. Tool Integration
Import the generated MLDS into your security modeling tool.  
Use the model for risk assessments, mitigation strategies, or further refinements.

---

## Migration Notes (MLDS → MMLDSI)

- **From single TXT to modules:** Split stable concepts (types/coordinates) into *base modules* and variable parts (lighting, platform variants) into *extension modules*.  
- **Profiles as compositions:** Combine modules + guards per tool/version (e.g., Unity 2022 LTS).  
- **Staged prompting:** Build Rule Decks once; reuse them across scenarios to reduce prompt length/churn.  
- **Validation before import:** Keep syntax and semantics checks close to the modules that introduce the constraints.

---

## Tips & Notes

### Adjust Level of Detail
You can customize the Meta-Language or the module set in a profile to provide more (or fewer) details, depending on your needs.

### Manual + Programmatic Validation
For security-critical use cases, validate both manually and via the Gatekeeper before using results in production.

### Extend as Needed
The modular approach is flexible. Add new modules, attributes, or relationship types as your domain requirements evolve.

### Python Requirements
The scripts in `mmldsi/tools/` are lightweight and use Python 3.x standard library.


---

We wish you success exploring these **MLDS (Meta-Language-defined Structures)** examples!  
If you have questions or feedback, feel free to create Issues or submit Pull Requests.
