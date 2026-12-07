import os

# Ayam Betutu Bali: Balinese slow-steamed chicken in spice paste, wrapped in
# banana leaves so the steam carries the aromatics into the meat.
ENTRY = """AYAM BETUTU BALI (serves 4)
Rub 1 whole chicken (1.2 kg) with 1 tbsp salt and the juice of 2 limes; rest 15 minutes.
Grind to a paste: 8 shallots, 5 garlic cloves, 5 cm turmeric, 3 cm ginger, 3 cm galangal, 5 red chillies, 1 tsp coriander, 1 tsp shrimp paste, 2 candlenuts.
Fry the paste in 3 tbsp oil over medium heat until fragrant, about 5 minutes.
Stuff the chicken with the paste and 2 bruised lemongrass stalks, then wrap tightly in banana leaves and foil.
Steam 1 hour, then roast at 180C for 45 minutes until the meat falls off the bone.
Serve with steamed rice, sambal matah and cucumber. The leaves trap the spice steam, so the meat turns golden, fragrant and meltingly tender."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
