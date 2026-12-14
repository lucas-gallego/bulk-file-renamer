"""Preview or apply a filename prefix to regular files in one directory."""
import argparse
import os
from pathlib import Path


def plan(folder, prefix, extension):
    if not prefix.strip() or any(c in prefix for c in "/\\:\0") or prefix.startswith("."):
        raise ValueError("Préfixe invalide.")
    jobs = []
    existing = {p.name.casefold() for p in folder.iterdir()}
    for p in sorted(folder.iterdir()):
        if p.is_symlink() or not p.is_file() or p.name.startswith("."):
            continue
        if p.name.casefold().startswith(prefix.casefold()):
            continue
        if p.suffix.casefold() != "." + extension.lstrip(".").casefold():
            continue
        target = p.with_name(prefix + p.name)
        if target.name.casefold() in existing:
            raise FileExistsError(target.name)
        existing.add(target.name.casefold())
        jobs.append((p, target))
    return jobs


def apply(jobs):
    for source, target in jobs:
        # Atomic creation of each destination, without replacing an existing file.
        os.link(source, target, follow_symlinks=False)
        source.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--ext", default="pdf")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    jobs = plan(args.folder, args.prefix, args.ext)
    for source, target in jobs:
        print(f"{source.name!r} → {target.name!r}")
    if args.apply:
        apply(jobs)
    print("Renommés" if args.apply else "Simulation", len(jobs))
