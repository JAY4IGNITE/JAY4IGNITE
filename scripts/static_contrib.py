"""Remove motion from the two contribution views displayed in the README.

Run after the 3D contribution generator. Its base SVG attributes already
describe the completed bars; the animation elements only add entrance effects.
"""

from pathlib import Path
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
ET.register_namespace("", "http://www.w3.org/2000/svg")


if __name__ == "__main__":
    for name in ("profile-night-green.svg", "profile-gitblock.svg"):
        path = ROOT / "profile-3d-contrib" / name
        tree = ET.parse(path)
        for parent in tree.iter():
            for child in list(parent):
                if child.tag.rsplit("}", 1)[-1] in ("animate", "animateTransform"):
                    parent.remove(child)
        tree.write(path, encoding="utf-8", xml_declaration=False)
