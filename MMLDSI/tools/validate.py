#!/usr/bin/env python3
"""
Lightweight validator (no external deps).
Validates:
- structural essentials (presence of fields)
- value domain checks (enums, positive dimensions)
- id uniqueness
- group reference consistency
- referenceObject existence for relative positioning
- specification: no coords/relations text
"""
import os, json, argparse, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REL_ENUM = {
    "in_front_of_positive_z",
    "behind_negative_z",
    "left_of_negative_x",
    "right_of_positive_x",
    "on_top_of",
    "below",
    "next_to",
    "over",
}

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def positive_dims(d):
    return all(isinstance(d.get(k), (int,float)) and d.get(k) > 0 for k in ("width","height","depth"))

def check_spec_text(spec):
    # forbid common coordinate/relation hints
    bad_patterns = [
        r"\bx\s*:\s*-?\d+(\.\d+)?",
        r"\by\s*:\s*-?\d+(\.\d+)?",
        r"\bz\s*:\s*-?\d+(\.\d+)?",
        r"\b(in_front_of|behind|left_of|right_of|on_top_of|below|next_to|over)\b"
    ]
    for bp in bad_patterns:
        if re.search(bp, spec, flags=re.IGNORECASE):
            return False
    return True

def collect_ids(obj):
    ids = set()
    def walk(o):
        if isinstance(o, dict):
            if "objectId" in o:
                ids.add(o["objectId"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for i in o:
                walk(i)
    walk(obj)
    return ids

def ref_ok(all_ids, relpos):
    ref = relpos.get("referenceObject")
    return ref in all_ids

def validate(data):
    errs = []

    if "scene" not in data:
        errs.append("root.scene missing")
        return errs
    sc = data["scene"]
    for req in ("sceneName","environment","objects"):
        if req not in sc:
            errs.append(f"scene.{req} missing")

    env = sc.get("environment", {})
    if env.get("type") not in ("indoor","outdoor","custom"):
        errs.append("environment.type invalid or missing")
    dims = env.get("dimensions", {})
    if not positive_dims(dims):
        errs.append("environment.dimensions invalid (must be positive numbers)")

    # groups
    groups = sc.get("objectGroups", {})
    # ids
    all_ids = set()
    for obj in sc.get("objects", []):
        oid = obj.get("objectId")
        if not oid:
            errs.append("objectId missing on top level object")
            continue
        if oid in all_ids:
            errs.append(f"duplicate objectId: {oid}")
        all_ids.add(oid)

        # required fields
        for req in ("objectType","position","rotation","dimensions","specification"):
            if req not in obj:
                errs.append(f"{oid}: missing field '{req}'")

        # dims positive
        if "dimensions" in obj and not positive_dims(obj["dimensions"]):
            errs.append(f"{oid}: dimensions not positive")

        # group in groups if set
        g = obj.get("group")
        if g and g not in groups:
            errs.append(f"{oid}: group '{g}' not defined in objectGroups")

        # spec: no coords/relations
        spec = obj.get("specification","")
        if not check_spec_text(spec):
            errs.append(f"{oid}: specification contains coordinates or relations")

        # relative positioning must refer to existing object
        rel = obj.get("relativePositioning")
        if rel:
            if rel.get("relation") not in REL_ENUM:
                errs.append(f"{oid}: invalid relation '{rel.get('relation')}'")
            if not ref_ok(all_ids, rel):
                errs.append(f"{oid}: referenceObject '{rel.get('referenceObject')}' not found")

        # children recursively
        def walk_child(parent, child):
            cid = child.get("objectId","<unknown>")
            if cid in all_ids:
                errs.append(f"duplicate objectId (child): {cid}")
            all_ids.add(cid)

            for req in ("objectType","rotation","dimensions","relativePositioning","specification"):
                if req not in child:
                    errs.append(f"{cid}: missing field '{req}'")

            if "dimensions" in child and not positive_dims(child["dimensions"]):
                errs.append(f"{cid}: dimensions not positive")

            g = child.get("group")
            if g and g not in groups:
                errs.append(f"{cid}: group '{g}' not defined in objectGroups")

            spec = child.get("specification","")
            if not check_spec_text(spec):
                errs.append(f"{cid}: specification contains coordinates or relations")

            relc = child.get("relativePositioning")
            if relc:
                if relc.get("relation") not in REL_ENUM:
                    errs.append(f"{cid}: invalid relation '{relc.get('relation')}'")
                # reference can be to parent or any known id so far
                if not ref_ok(all_ids, relc):
                    errs.append(f"{cid}: referenceObject '{relc.get('referenceObject')}' not found")

            for sub in child.get("children", []):
                walk_child(child, sub)

        for ch in obj.get("children", []):
            walk_child(obj, ch)

    return errs

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    args = ap.parse_args()
    data = load_json(args.input)
    errs = validate(data)
    if errs:
        print("INVALID:")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    else:
        print("VALID ✅")

if __name__ == "__main__":
    main()
