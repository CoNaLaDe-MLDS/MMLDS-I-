#!/usr/bin/env python3
"""
Prompt Composer
- Liest ein Profil (JSON)
- Lädt Module (JSON) aus 'modules/'
- Sortiert sie nach Abhängigkeiten (requires)
- Erzeugt ein kondensiertes Regeldeck (Text) für Stufe 1
"""
import os, json, argparse, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def topo_sort(mods):
    # Kahn
    module_ids = {m["moduleId"]: m for m in mods}
    in_deg = {m["moduleId"]: 0 for m in mods}
    reqs = collections.defaultdict(list)
    for m in mods:
        for r in m.get("requires", []):
            # require by moduleId (not filename) – we'll rely on exact IDs in this bundle
            in_deg[m["moduleId"]] += 1
            reqs[r].append(m["moduleId"])
    queue = [mid for mid, deg in in_deg.items() if deg == 0]
    order = []
    while queue:
        mid = queue.pop(0)
        order.append(mid)
        for nxt in reqs.get(mid, []):
            in_deg[nxt] -= 1
            if in_deg[nxt] == 0:
                queue.append(nxt)
    # append dangling (if any)
    for mid in module_ids:
        if mid not in order:
            order.append(mid)
    return [module_ids[mid] for mid in order]

def condense(mod):
    out = []
    out.append(f"MODULE {mod['moduleId']}@{mod.get('version','')}")
    if "interfaces" in mod:
        types = mod["interfaces"].get("types", {})
        rels = mod["interfaces"].get("relations", [])
        if types:
            out.append("  TYPES:")
            for tname, tdef in types.items():
                out.append(f"    - {tname}: {tdef}")
        if rels:
            out.append("  RELATIONS:")
            for r in rels:
                out.append(f"    - {r}")
    if "rules" in mod:
        out.append("  RULES:")
        rules = mod["rules"]
        if isinstance(rules, list):
            for r in rules:
                out.append(f"    - {r}")
        elif isinstance(rules, dict):
            for k, arr in rules.items():
                out.append(f"    - {k}:")
                for r in arr:
                    out.append(f"        • {r}")
    if "validators" in mod:
        out.append("  VALIDATORS:")
        for v in mod["validators"]:
            out.append(f"    - {v}")
    if "guards" in mod:
        out.append("  GUARDS:")
        for g in mod["guards"]:
            out.append(f"    - {g}")
    return "\n".join(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    with open(args.profile, "r", encoding="utf-8") as f:
        profile = json.load(f)

    module_files = profile["modules"]
    loaded = []
    for mf in module_files:
        path = os.path.join(ROOT, "modules", mf)
        with open(path, "r", encoding="utf-8") as fm:
            loaded.append(json.load(fm))

    ordered = topo_sort(loaded)

    # Header
    lines = []
    lines.append(f"# RULE DECK for profile: {profile.get('profileId','(unnamed)')}")
    lines.append(f"# order_policy: {profile.get('order_policy','')} | conflict_policy: {profile.get('conflict_policy','')}")
    if profile.get("guards"):
        lines.append(f"# active guards: {', '.join(profile['guards'])}")
    lines.append("")

    # Compose
    for m in ordered:
        lines.append(condense(m))
        lines.append("")

    outp = os.path.join(ROOT, os.path.relpath(args.out, ROOT))
    with open(outp, "w", encoding="utf-8") as fo:
        fo.write("\n".join(lines))

    print(f"Rule deck written to: {outp}")

if __name__ == "__main__":
    main()
