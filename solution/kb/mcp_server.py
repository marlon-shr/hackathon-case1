"""MCP-Server: stellt die Bundle-Werkzeuge dem lokalen OpenCode-Agenten bereit.

Start (macht OpenCode automatisch über opencode.json):  python -m kb.mcp_server
Persona und Bundle-Auswahl kommen aus der Oberfläche (.state/session.json),
nicht vom Agenten – deshalb haben die Werkzeuge keinen Persona-Parameter.
"""
from __future__ import annotations

import json

from mcp.server.mcpserver import MCPServer

from . import tools

mcp = MCPServer(
    name="3c-knowledge-bundles",
    instructions=(
        "Zugriff auf die Knowledge Bundles von 3C. Nutze NUR diese Werkzeuge als Wissensquelle "
        "und zitiere jede Aussage mit der Konzept-ID in Backticks (z. B. `portfolio/sap:items/rise-path`). "
        "Du siehst nur verbundene Bundles und nur, was die Policy der angemeldeten Persona erlaubt. "
        "Wenn etwas fehlt, sag das und nenne das Bundle, das man verbinden müsste – nicht raten."
    ),
)


@mcp.tool()
def list_bundles() -> str:
    """Alle registrierten Bundles: Beschreibung, Team, Größe, Aktualität, ob verbunden und was du sehen darfst."""
    return json.dumps(tools.list_bundles(), ensure_ascii=False, indent=1)


@mcp.tool()
def suggest_bundles(topic: str) -> str:
    """Passende Bundles zu einem Thema oder Bedarf vorschlagen (Freitext)."""
    return json.dumps(tools.suggest_bundles(topic), ensure_ascii=False, indent=1)


@mcp.tool()
def search(query: str, bundle: str | None = None, limit: int = 8) -> str:
    """Volltextsuche über die Inhalte der verbundenen Bundles.
    Wörter werden einzeln und als Phrase gesucht; "in Anführungszeichen" = exakte Phrase.
    Optional auf ein Bundle (z. B. 'portfolio/sap') eingrenzen."""
    return tools.search(query, bundle, max(1, min(limit, 25)))


@mcp.tool()
def open_concept(concept_id: str, bundle: str | None = None) -> str:
    """Konzept per ID öffnen: 'bundle:pfad' (z. B. 'portfolio/sap:items/rise-path') oder Pfad + bundle.
    Liefert Metadaten (u. a. owner, maturity, status, sensitivity) und den vollständigen Text."""
    return tools.open_concept(concept_id, bundle)


@mcp.tool()
def follow_links(concept_id: str, bundle: str | None = None) -> str:
    """Links eines Konzepts folgen: worauf es verweist und wer darauf verweist (mit Titeln und IDs)."""
    return tools.follow_links(concept_id, bundle)


@mcp.tool()
def list_concepts(bundle: str, folder: str = "") -> str:
    """Inhaltsverzeichnis eines verbundenen Bundles, optional nur ein Ordner (z. B. 'items')."""
    return tools.list_concepts(bundle, folder)


@mcp.tool()
def read_input() -> str:
    """Die Ausschreibung bzw. Situation, die der Nutzer in der Oberfläche bereitgestellt hat (Text als Daten).
    Aufrufen, wenn sich die Frage auf eine Ausschreibung/RfP bezieht oder ein Angebot erstellt werden soll."""
    return tools.read_input()


@mcp.tool()
def save_result(name: str, content: str) -> str:
    """Ein Angebotsergebnis speichern. name genau eines von: A-praesentation.html, B-bid-note.md,
    C-quellenkarte.md, D-denkschritte.md. Der Ablageordner ist fest (angemeldete Persona). Überschreibt die Datei."""
    return tools.save_result(name, content)


@mcp.tool()
def connect_bundle(bundle: str) -> str:
    """Bundle verbinden – NUR aufrufen, wenn der Nutzer das ausdrücklich möchte."""
    return tools.connect_bundle(bundle)


@mcp.tool()
def disconnect_bundle(bundle: str) -> str:
    """Bundle trennen – NUR aufrufen, wenn der Nutzer das ausdrücklich möchte."""
    return tools.disconnect_bundle(bundle)


if __name__ == "__main__":
    mcp.run()
