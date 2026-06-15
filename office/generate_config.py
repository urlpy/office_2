"""Generate Configuration.xml from config.yaml.

Eliminates duplicated Language/ExcludeApp elements across products by
defining shared settings once in the YAML source and expanding them
during generation.
"""

from __future__ import annotations

import xml.dom.minidom as minidom
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_YAML = SCRIPT_DIR / "config.yaml"
OUTPUT_XML = SCRIPT_DIR / "Configuration.xml"


def load_config(path: Path = CONFIG_YAML) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def build_product_element(product: dict, shared: dict) -> ET.Element:
    """Build a <Product> element with shared Language/ExcludeApp children."""
    elem = ET.SubElement(ET.Element("dummy"), "Product")
    elem.set("ID", product["id"])
    elem.set("PIDKEY", product["pidkey"])

    ET.SubElement(elem, "Language").set("ID", shared["language"])

    for app_id in shared["exclude_apps"]:
        ET.SubElement(elem, "ExcludeApp").set("ID", app_id)

    return elem


def generate_xml(config: dict) -> str:
    """Generate the full Configuration.xml content from config dict."""
    root = ET.Element("Configuration")
    root.set("ID", config["configuration_id"])

    add_cfg = config["add"]
    add_elem = ET.SubElement(root, "Add")
    add_elem.set("OfficeClientEdition", add_cfg["office_client_edition"])
    add_elem.set("Channel", add_cfg["channel"])

    shared = config["shared"]
    for product in config["products"]:
        product_elem = build_product_element(product, shared)
        add_elem.append(product_elem)

    for prop_name, prop_value in config["properties"].items():
        prop_elem = ET.SubElement(root, "Property")
        prop_elem.set("Name", prop_name)
        prop_elem.set("Value", prop_value)

    updates_elem = ET.SubElement(root, "Updates")
    updates_elem.set("Enabled", config["updates"]["enabled"])

    app_settings_elem = ET.SubElement(root, "AppSettings")
    for setting in config["app_settings"]:
        user_elem = ET.SubElement(app_settings_elem, "User")
        user_elem.set("Key", setting["key"])
        user_elem.set("Name", setting["name"])
        user_elem.set("Value", setting["value"])
        user_elem.set("Type", setting["type"])
        user_elem.set("App", setting["app"])
        user_elem.set("Id", setting["setting_id"])

    raw_xml = ET.tostring(root, encoding="unicode", short_empty_elements=True)
    pretty = minidom.parseString(raw_xml).toprettyxml(indent="  ", encoding=None)
    # Remove the XML declaration line that minidom adds
    lines = pretty.splitlines()
    if lines and lines[0].startswith("<?xml"):
        lines = lines[1:]
    # Add space before /> for self-closing tags to match ODT style
    result = "\n".join(lines) + "\n"
    return result.replace("/>", " />").replace("  />", " />")


def main() -> None:
    config = load_config()
    xml_content = generate_xml(config)
    OUTPUT_XML.write_text(xml_content, encoding="utf-8")
    print(f"Generated {OUTPUT_XML}")


if __name__ == "__main__":
    main()
