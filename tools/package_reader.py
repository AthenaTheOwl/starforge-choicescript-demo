"""Package the released route for readers who want to play without a server."""

from pathlib import Path
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
VENDOR = ROOT / "tools" / "vendor" / "choicescript"


def main() -> None:
    with tempfile.TemporaryDirectory() as work:
        directory = Path(work)
        page = directory / "Play Starforge.html"
        # The vendor compiler loads its scene-list generator in Node's global
        # context. Both must resolve the same published web directory.
        preload = directory / "compiler-context.cjs"
        preload.write_text("global.rootDir = process.argv[3] + '/';\n", encoding="utf-8")
        subprocess.run(
            ["node", "--require", str(preload), "compile.js", str(page), str(WEB)],
            cwd=VENDOR, check=True,
        )
        files = {
            page.name: page,
            "ChoiceScript-LICENSE.txt": VENDOR / "LICENSE.txt",
            "OpenDyslexic-LICENSE.txt": WEB / "OpenDyslexic-LICENSE.txt",
            "Project-LICENSE.txt": ROOT / "LICENSE",
        }
        for font in WEB.glob("OpenDyslexic-*.woff2"):
            # The bundled stylesheet requests BoldItalic without the hyphen.
            files[font.name.replace("Bold-Italic", "BoldItalic")] = font
        dest = ROOT / "docs" / "starforge-act-1.zip"
        with ZipFile(dest, "w") as archive:
            for name, path in sorted(files.items()):
                archive.writestr(ZipInfo(name), path.read_bytes(), compress_type=ZIP_DEFLATED)
        print(f"Packaged {dest.name} ({len(files)} files)")


if __name__ == "__main__":
    main()
