"""Material Symbols helper. Use mi('school', 22) in HTML strings."""
def mi(name, size=20, color=None, weight=500, fill=False, cls=""):
    parts = [f"font-size:{size}px",
             f"font-variation-settings:'FILL' {1 if fill else 0},'wght' {weight},'GRAD' 0,'opsz' 24",
             "vertical-align:middle"]
    if color: parts.append(f"color:{color}")
    style = ";".join(parts)
    klass = ("msi " + cls).strip()
    # NOTE: uses SINGLE quotes for attrs so it can sit inside "..." Python strings.
    return f"<span class='{klass}' style='{style}'>{name}</span>"
