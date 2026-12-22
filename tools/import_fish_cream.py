#!/usr/bin/env python3

# IMPORT FISH CAMO CREAM
# ----------------------
# Folds Fisher's Fish Camo Cream (https://github.com/RSpeekenbrink/fish_camo_cream, APL-SA) into
# addons/cream, which is licensed APL-SA for that reason - keep everything derived from Fish
# inside that folder. Fish's camo faces are vanilla heads with a swapped material that lays one shared
# cream texture over the head, so the import copies his materials and textures, rewrites their
# paths to this mod's, and writes the config for the heads CFR also supports.
#
# Usage: python tools/import_fish_cream.py <path to a fish_camo_cream checkout>
#
# Writes (overwriting):
#   addons/cream/data/<kit>/<variant>/   materials and textures
#   addons/cream/CfgFaces.hpp            one face class per head, kit and variant
#   addons/cream/CfgCamo.hpp             categories and schemes for cfr_common's registry
#   addons/cream/data/UI/icon_cream_ca.paa      ACE action icon for the cream schemes
#   addons/cream/data/UI/gear_<Kit>_Cream.paa   inventory icons for the cream sticks
#   addons/cream/data/sticks/            Fish's kit models for the cream sticks, with their
#                                        textures scaled down to MODEL_TEXTURE_SIZE
#
# Needs Pillow and HEMTT (for PAA conversion) on PATH.

import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ADDON = REPO / "addons" / "cream"
KITS = ["desert", "europe", "snow", "tropical"]
VARIANTS = ["regular", "dark", "half", "light"]
STICKS = ADDON / "data" / "sticks"
# Fish's kit textures are 4096x4096 (~18 MB per kit); a small tube doesn't need that
MODEL_TEXTURE_SIZE = 1024

# a full class, or a one-line "{};" alias (Fish's Default_* faces, which CFR doesn't need)
FACE_RE = re.compile(r"class (\w+)_fish_(\w+?)_(\w+?)_cream\s*:\s*(\w+)\s*\{(\};|.*?\n\};)", re.S)
PROP_RE = re.compile(r"(material|materialWounded1|materialWounded2)\s*=\s*QPATHTOF\(heads\\(\w+)_cream\\(\w+\.rvmat)\)")
DLC_RE = re.compile(r'dlc\s*=\s*"(\w+)"')
FISH_PATH_RE = re.compile(r"z\\fish_camo_cream\\addons\\(\w+)\\heads\\(\w+)_cream\\", re.I)
REGISTRY_FACE_RE = re.compile(r"^\s*class (\w+) \{", re.M)
# Fish's m_greek_02 and m_greek_04 have this empty mask where every other face material has the
# variant's cream.paa, so those two heads would show no cream
EMPTY_CREAM_STAGE_RE = re.compile(r'(class Stage2\s*\{\s*texture\s*=\s*)"#\(argb,8,8,3\)color\((?:0(?:\.0)?,){3}0(?:\.0)?,MC\)"')


def cfr_base_faces() -> list[str]:
    """Base faces CFR registers, in its own order."""
    text = (REPO / "addons" / "faces" / "CfgCamoRegistry.hpp").read_text(encoding="utf-8")
    block = text.split("class CfgCamoBaseFaces {", 1)[1].split("\n};", 1)[0]
    return REGISTRY_FACE_RE.findall(block)


def read_fish_faces(fish: Path) -> dict:
    """(head, kit, variant) -> {"material": (variant, file), ..., "dlc": str|None}"""
    faces = {}
    for kit in KITS:
        for hpp in (fish / "addons" / kit).glob("CfgFaces*.hpp"):
            for head, fkit, variant, parent, body in FACE_RE.findall(hpp.read_text(encoding="utf-8")):
                if body == "};":
                    continue
                if head != parent or fkit != kit or variant not in VARIANTS:
                    sys.exit(f"{hpp.name}: unexpected face class {head}_fish_{fkit}_{variant}_cream : {parent}")
                props = {name: (folder, file) for name, folder, file in PROP_RE.findall(body)}
                if len(props) != 3 or any(folder != variant for folder, _ in props.values()):
                    sys.exit(f"{hpp.name}: {head} {variant}: unexpected materials {props}")
                dlc = DLC_RE.search(body)
                props["dlc"] = dlc.group(1) if dlc else None
                faces[(head, kit, variant)] = props
    return faces


def copy_assets(fish: Path, faces: dict, heads: list[str]) -> None:
    """Copy the referenced materials, and the textures they use, with paths rewritten."""
    if (ADDON / "data").exists():
        shutil.rmtree(ADDON / "data")
    textures = set()
    for (head, kit, variant), props in faces.items():
        if head not in heads:
            continue
        for prop in ("material", "materialWounded1", "materialWounded2"):
            file = props[prop][1]
            dst = ADDON / "data" / kit / variant / file
            if dst.exists():
                continue
            src = fish / "addons" / kit / "heads" / f"{variant}_cream" / file
            text = src.read_text(encoding="utf-8")
            for m in FISH_PATH_RE.finditer(text):
                if (m.group(1).lower(), m.group(2).lower()) != (kit, variant):
                    sys.exit(f"{src}: references another kit or variant: {m.group(0)}")
            text = FISH_PATH_RE.sub(lambda m: f"z\\cfr\\addons\\cream\\data\\{kit}\\{variant}\\", text)
            if prop == "material" and "cream.paa" not in text:
                text, fixed = EMPTY_CREAM_STAGE_RE.subn(
                    lambda m: f'{m.group(1)}"z\\cfr\\addons\\cream\\data\\{kit}\\{variant}\\cream.paa"', text)
                if not fixed:
                    sys.exit(f"{src}: face material without a cream layer, and not the known empty-mask case")
            text = text.replace("\t", "    ")  # the repo's style check rejects tabs
            if "fish_camo_cream" in text.lower():
                sys.exit(f"{src}: a Fish path is left after rewriting")
            textures.update((kit, variant, t) for t in re.findall(r"cream\\data\\\w+\\\w+\\(\w+\.paa)", text))
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8", newline="\n")
    for kit, variant, file in sorted(textures):
        shutil.copyfile(fish / "addons" / kit / "heads" / f"{variant}_cream" / file,
                        ADDON / "data" / kit / variant / file)
    (ADDON / "data" / "UI").mkdir(parents=True)
    shutil.copyfile(fish / "addons" / "common" / "ui" / "icon_camocream_ca.paa",
                    ADDON / "data" / "UI" / "icon_cream_ca.paa")
    for kit in KITS:
        shutil.copyfile(fish / "addons" / kit / "ui" / f"item_{kit}.paa",
                        ADDON / "data" / "UI" / f"gear_{kit.capitalize()}_Cream.paa")


def face_class(head: str, kit: str, variant: str) -> str:
    return f"{head}_{kit.capitalize()}_{variant.capitalize()}"


def write_faces(faces: dict, heads: list[str]) -> None:
    out = ["// GENERATED by tools/import_fish_cream.py from Fish Camo Cream - do not edit by hand.",
           "// Each class is the vanilla head itself with Fish's cream material swapped in, so every",
           "// property the real head overrides (hairline, textures, name) carries over.",
           "",
           "class CfgFaces {",
           "    class Default;",
           "    class Man_A3: Default {"]
    out += [f"        class {head};" for head in heads]
    for head in heads:
        for kit in KITS:
            for variant in VARIANTS:
                p = faces[(head, kit, variant)]
                out += ["",
                        f"        class GVAR({face_class(head, kit, variant)}): {head} {{",
                        "            author = AUTHOR;",
                        "            identityTypes[] = {};"]
                for prop in ("material", "materialWounded1", "materialWounded2"):
                    out.append(f"            {prop} = QPATHTOF(data\\{kit}\\{variant}\\{p[prop][1]});")
                out.append("            disabled = 1;")
                if p["dlc"]:
                    out.append(f'            dlc = "{p["dlc"]}";')
                out.append("        };")
    out += ["    };", "};", ""]
    (ADDON / "CfgFaces.hpp").write_text("\n".join(out), encoding="utf-8", newline="\n")


def write_registry(heads: list[str]) -> None:
    out = ["// GENERATED by tools/import_fish_cream.py - do not edit by hand. Registers the camo creams",
           "// with cfr_common through the same config extension any other addon would use; see",
           "// addons/common/CfgCamo.hpp for what each class means.",
           "",
           "// one category per cream stick",
           "class CfgCamoCategories {"]
    for kit in KITS:
        out += [f"    class {kit}_cream {{",
                f"        displayName = CSTRING({kit});",
                f"        items[] = {{QGVAR({kit.capitalize()}_CreamStick)}};"]
        if kit == "snow":
            out.append("        whiteBox = 1;")
        out.append("    };")
    out += ["};", "", "class CfgCamoSchemes {"]
    for kit in KITS:
        for variant in VARIANTS:
            out += [f"    class Cream{kit.capitalize()}{variant.capitalize()} {{",
                    f"        displayName = CSTRING({kit}_{variant});",
                    f"        shortName = CSTRING({variant});",
                    "        icon = QPATHTOF(data\\UI\\icon_cream_ca.paa);",
                    f"        items[] = {{QGVAR({kit.capitalize()}_CreamStick)}};",
                    f"        categories[] = {{\"{kit}_cream\"}};",
                    "        class Faces {"]
            out += [f"            {head} = QGVAR({face_class(head, kit, variant)});" for head in heads]
            out += ["        };", "    };"]
    out += ["};", ""]
    (ADDON / "CfgCamo.hpp").write_text("\n".join(out), encoding="utf-8", newline="\n")

def _cstr(data: bytes, pos: int) -> tuple[bytes, int]:
    end = data.index(b"\0", pos)
    return data[pos:end], end + 1


def rewrite_mlod(data: bytes, rename) -> bytes:
    """Re-serialise an MLOD p3d with each face's texture and material passed through rename().

    The whole file is parsed, so anything unexpected stops the import instead of producing a
    model that looks fine and breaks at binarisation. Face strings are variable-length and
    nothing in the format points at them by offset, so they can change length safely.
    """
    magic, version, nlods = struct.unpack_from("<4sII", data, 0)
    if magic != b"MLOD":
        sys.exit("not an MLOD p3d")
    out, pos = bytearray(data[:12]), 12
    for _ in range(nlods):
        sig, v1, v2, npoints, nnormals, nfaces, flags = struct.unpack_from("<4s6I", data, pos)
        if sig != b"P3DM" or v1 != 0x1C:
            sys.exit(f"unsupported LOD header {sig} {v1:#x}")
        head = 28 + npoints * 16 + nnormals * 12
        out += data[pos:pos + head]
        pos += head
        for _ in range(nfaces):
            out += data[pos:pos + 72]  # vertex count, 4 vertices, flags
            pos += 72
            for _ in range(2):  # texture, material
                text, pos = _cstr(data, pos)
                out += rename(text) + b"\0"
        if data[pos:pos + 4] != b"TAGG":
            sys.exit("expected TAGG after the faces")
        start, pos = pos, pos + 4
        while True:
            name, pos = _cstr(data, pos + 1)  # active flag, then name
            (size,) = struct.unpack_from("<I", data, pos)
            pos += 4 + size
            if name == b"#EndOfFile#":
                break
        pos += 4  # LOD resolution
        out += data[start:pos]
    if pos != len(data):
        sys.exit(f"{len(data) - pos} unexpected trailing bytes")
    return bytes(out)


def scale_texture(src: Path, dst: Path, tmp: Path) -> None:
    from PIL import Image
    png = tmp / (dst.stem + ".png")
    subprocess.run(["hemtt", "utils", "paa", "convert", str(src), str(png)], check=True, capture_output=True)
    Image.open(png).resize((MODEL_TEXTURE_SIZE, MODEL_TEXTURE_SIZE), Image.LANCZOS).save(png)
    dst.unlink(missing_ok=True)
    subprocess.run(["hemtt", "utils", "paa", "convert", str(png), str(dst)], check=True, capture_output=True)


def import_kit_models(fish: Path) -> None:
    """Fish's kit models for the cream sticks, retargeted at this addon's copies."""
    STICKS.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for kit in KITS:
            name = f"{kit.capitalize()}_Cream"
            src = fish / "addons" / kit / "data"
            fish_dir = f"z\\fish_camo_cream\\addons\\{kit}\\data\\cam_{kit}"
            paths = {
                f"{fish_dir}.rvmat": f"z\\cfr\\addons\\cream\\data\\sticks\\{name}.rvmat",
                **{f"{fish_dir}_{t}.paa": f"z\\cfr\\addons\\cream\\data\\sticks\\{name}_{t}.paa"
                   for t in ("co", "nohq", "smdi")},
            }
            lower = {k.lower(): v for k, v in paths.items()}

            def rename(text: bytes) -> bytes:
                if not text:
                    return text
                new = lower.get(text.decode("ascii").lower())
                if new is None:
                    sys.exit(f"cam_{kit}.p3d: unexpected face path {text!r}")
                return new.encode("ascii")

            model = rewrite_mlod((src / f"cam_{kit}.p3d").read_bytes(), rename)
            (STICKS / f"{name}.p3d").write_bytes(model)

            rvmat = (src / f"cam_{kit}.rvmat").read_text(encoding="utf-8").replace("\t", "    ")
            for old, new in paths.items():
                rvmat = re.sub(re.escape(old), lambda _: new, rvmat, flags=re.I)
            if "fish_camo_cream" in rvmat.lower():
                sys.exit(f"cam_{kit}.rvmat: a Fish path is left after rewriting")
            (STICKS / f"{name}.rvmat").write_text(rvmat, encoding="utf-8", newline="\n")

            for t in ("co", "nohq", "smdi"):
                scale_texture(src / f"cam_{kit}_{t}.paa", STICKS / f"{name}_{t}.paa", Path(tmp))


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: import_fish_cream.py <fish_camo_cream checkout>")
    fish = Path(sys.argv[1])
    faces = read_fish_faces(fish)
    fish_heads = {head for head, _, _ in faces}
    heads = [h for h in cfr_base_faces() if h in fish_heads]
    for head in heads:
        missing = [(k, v) for k in KITS for v in VARIANTS if (head, k, v) not in faces]
        if missing:
            sys.exit(f"{head}: Fish has no face for {missing}")
    copy_assets(fish, faces, heads)
    write_faces(faces, heads)
    write_registry(heads)
    import_kit_models(fish)
    skipped = sorted(fish_heads - set(heads))
    print(f"{len(heads)} heads x {len(KITS)} kits x {len(VARIANTS)} variants imported")
    print(f"Fish heads CFR doesn't register, skipped: {', '.join(skipped)}")


if __name__ == "__main__":
    main()
