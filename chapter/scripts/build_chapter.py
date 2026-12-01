"""Build the SFI chapter with publisher fonts and TeX Live's font directories."""
from pathlib import Path
import os
import subprocess
import xml.etree.ElementTree as ET

chapter = Path(__file__).resolve().parents[1]
template = chapter.parent / "SFI_Theoretical_Lectures_in_Ecology_Template_for_Contributors"
output = chapter / "build"
output.mkdir(exist_ok=True)

# XeTeX resolves filenames with kpathsea and family names with fontconfig.
config = ET.Element("fontconfig")
system_config = os.environ.get("FONTCONFIG_FILE", "/etc/fonts/fonts.conf")
ET.SubElement(config, "include").text = system_config
ET.SubElement(config, "cachedir").text = str(output / "font-cache")
# Some Linux distributions install web and print versions of the same family.
# The XeTeX PDF driver can embed the print fonts.
reject = ET.SubElement(ET.SubElement(config, "selectfont"), "rejectfont")
ET.SubElement(reject, "glob").text = "*.woff*"
ET.SubElement(config, "dir").text = str(template)
for filename in ("cmunbmr.otf", "Kurier-Regular.otf"):
    font = subprocess.check_output(["kpsewhich", filename], text=True).strip()
    if font:
        ET.SubElement(config, "dir").text = str(Path(font).parent)
config_path = output / "fonts.conf"
ET.ElementTree(config).write(config_path, encoding="utf-8", xml_declaration=True)
# Resolve the publisher's style and font files without writing into its directory.
build_env = {**os.environ, "FONTCONFIG_FILE": str(config_path)}
for key in ("TEXINPUTS", "OPENTYPEFONTS"):
    build_env[key] = os.pathsep.join((".", str(template), os.environ.get(key, "")))

subprocess.run(
    ["latexmk", "-xelatex", "-halt-on-error", "-interaction=nonstopmode",
     f"-outdir={output}", "MatterAndEnergy.tex"],
    cwd=chapter, env=build_env, check=True,
)
