import os

ENTRY = """Velvet Vanilla-Coffee Simmer Pot
Mix: 750 ml water; 35 g whole coffee beans, lightly cracked; 1 vanilla pod (3 g), split and scraped; 10 g dark brown sugar; 5 g cocoa powder; 2 bruised green cardamom pods; 3 orange-peel strips (10 g, no pith); 1 cinnamon stick (5 cm); 0.5 g salt.
1. Toast beans, cardamom and cinnamon in a dry pan, medium heat, 90 seconds.
2. Add the rest; bare-simmer 20 minutes, lid ajar. Never boil: whole beans keep the coffee mellow, not bitter.
3. Rest 10 minutes, then keep on lowest heat up to 2 hours, adding 100 ml water if needed.
Scent: silky vanilla over roasted coffee, deepened by cocoa and warm spice, lifted by orange—quiet luxury café, never sugary. Room scent only; do not drink or apply to skin. Never leave unattended; discard after use."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
