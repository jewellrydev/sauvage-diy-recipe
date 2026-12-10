import os

ENTRY = (
    "SAUVAGE AT HOME v1.0 \u2014 10ml EdP (20%), inspired-by formula, not the commercial one. "
    "CONCENTRATE (2.0g total): TOP \u2014 Calabrian bergamot EO 0.50g (25%); "
    "HEART \u2014 Sichuan pepper CO2 0.16g (8%), lavender EO 0.40g (20%), star anise EO 0.10g (5%); "
    "BASE \u2014 ambroxan 0.20g (10%), vanilla absolute 0.24g (12%), cedarwood EO 0.20g (10%), Iso E Super 0.20g (10%). "
    "MIX: base\u2192heart\u2192top into amber glass, swirl 30s. MACERATE 72h dark, 18\u201322\u00b0C, shake daily. "
    "DILUTE: add 8.0ml perfumer's alcohol 96% = 20% EdP. REST 48h, filter, bottle. "
    "SCALE: \u00d73 = 30ml (6.0g + 24.0ml alcohol). WEAR CHECK: judge at 0min/1h/6h \u2014 bergamot flash, peppered lavender, ambroxan-vanilla drydown. "
    "THE 72-HOUR NOSE GATE: any ratio change re-runs 72h maceration + 3-person blind sniff vs Dior Sauvage; fail = discard batch. "
    "LOG: record batch date, ratios and maceration start in sauvage-diy-v1.0. "
    "SAFETY: patch-test 24h on inner arm; alcohol flammable \u2014 no flame, ventilate; store dark, cool, labelled, away from children."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
