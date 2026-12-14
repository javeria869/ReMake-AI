# name|materials|new supplies|difficulty|minutes|purpose|steps (split by ;)
_DATA = """
Bottle Planter|plastic||Easy|20|Garden|Cut the bottle in half;Poke drainage holes;Add soil and a plant
Cardboard Desk Organizer|cardboard|glue|Easy|30|Organization|Cut a base and dividers;Glue the parts;Let dry
Glass Bottle Vase|glass|paint|Medium|40|Home Decoration|Wash and dry the bottle;Paint the outside;Let dry before use
Tin Can Pencil Holder|metal|glue|Easy|25|Organization|Clean the can and tape sharp edges;Cut paper or cloth to wrap it;Glue the wrap
Paper Gift Bag|paper|glue|Easy|15|Gifts|Fold paper around a box;Glue the side and base;Crease the top
No-Sew Tote Bag|fabric_textiles||Easy|30|Accessories|Use an old T-shirt and cut off sleeves and neck;Cut fringes along the bottom;Tie the fringes tightly
Bottle Piggy Bank|plastic|paint|Easy|30|Kids Craft|Ask an adult to cut a coin slot;Paint the bottle;Add eyes and ears
Cardboard Photo Frame|cardboard|glue|Easy|25|Home Decoration|Cut two rectangles;Cut a window in one;Glue three edges and insert a photo
Jar Fairy Light|glass|LED string lights|Easy|10|Home Decoration|Clean the jar;Place the lights inside;Tuck the battery pack under the lid
Can Herb Pot|metal||Easy|20|Garden|Smooth or tape sharp edges;Punch drainage holes with adult help;Add soil and seeds
Paper Bead Bracelet|paper|glue,string|Medium|60|Accessories|Cut long paper triangles;Roll and glue into beads;Thread onto string
Braided Fabric Rug|fabric_textiles|needle and thread|Medium|90|Home Decoration|Cut long strips;Braid them;Coil and stitch the braid
Fabric Covered Organizer|cardboard,fabric_textiles|glue|Medium|45|Organization|Build compartments from cardboard;Cut fabric to size;Glue fabric over the surfaces
Fabric Journal Cover|cardboard,fabric_textiles,paper|glue,string|Medium|60|Gifts|Stack and fold paper pages;Cover cardboard with fabric;Stitch the pages inside
Bottle Fabric Pouch|plastic,fabric_textiles|glue|Medium|40|Accessories|Cut the bottle base;Glue a fabric strip around the rim;Add a drawstring cut from cloth
Cardboard Drawer Unit|cardboard,plastic|glue|Medium|60|Organization|Cut bottle bases as small drawers;Build a cardboard shell to fit them;Glue and dry
Jar Storage Set|glass,paper|glue|Easy|15|Organization|Wash the jars;Write paper labels;Glue them on
Decoupage Jar|glass,paper|glue,brush|Easy|30|Home Decoration|Tear paper into small pieces;Brush glue on the jar and press paper on;Seal with more glue
Wrapped Can Organizer|metal,cardboard|glue|Easy|35|Organization|Tape sharp can edges;Cut a cardboard base;Glue several cans to it
Fabric Wrapped Can|metal,fabric_textiles|glue|Easy|20|Home Decoration|Tape sharp edges;Cut fabric to fit;Glue it around the can
Bottle Wind Spinner|plastic,metal|string|Medium|45|Garden|Cut the bottle into spiral strips;Attach clean can tabs;Hang with string
Self-Watering Planter|plastic,fabric_textiles||Easy|25|Garden|Cut the bottle in two;Thread a cloth wick through the cap;Fill the base with water and the top with soil
Cardboard Wall Shelf Decor|cardboard,paper|glue|Medium|50|Home Decoration|Cut hexagon strips;Cover with paper;Use only for very light decorations
Pop-up Greeting Card|cardboard,paper|glue|Easy|20|Gifts|Fold a cardboard card;Cut a paper pop-up shape;Glue it in the fold
Jar Gift Set|glass,fabric_textiles|string|Easy|15|Gifts|Fill a clean jar with small treats;Cover the lid with cloth;Tie with string
Paper Puppets|paper,cardboard|glue,colours|Easy|20|Kids Craft|Draw characters on paper;Stick them on cardboard strips;Colour them
Can Drum|metal,fabric_textiles|rubber bands|Easy|15|Kids Craft|Tape sharp edges;Stretch cloth over the open end;Secure with rubber bands
Bottle Cap Memory Game|plastic,paper|glue|Easy|20|Kids Craft|Collect pairs of caps;Draw matching pictures;Glue them inside (not for under-3s)
Phone Stand|cardboard||Easy|10|Organization|Cut two side pieces with a slot;Cut a back panel;Slide them together
Hanging Lantern|glass,metal|wire,LED candle|Medium|35|Home Decoration|Wrap wire around the jar neck;Decorate with can tabs;Insert an LED candle
"""

ALTERNATIVES = {
    "glue": "flour paste or tape", "paint": "old magazine paper",
    "string": "thin fabric strips", "needle and thread": "fabric glue",
    "brush": "a folded cloth", "colours": "coloured paper scraps",
    "wire": "strong string", "rubber bands": "tied string",
}


def _parse():
    projects = []
    for line in _DATA.strip().splitlines():
        name, materials, supplies, difficulty, minutes, purpose, steps = line.split("|")
        materials = materials.split(",")
        supplies = [s for s in supplies.split(",") if s]
        projects.append({
            "name": name, "materials": materials, "supplies": supplies,
            "difficulty": difficulty, "minutes": int(minutes), "purpose": purpose,
            "steps": steps.split(";"),
            "eco_score": round(100 * len(materials) / (len(materials) + len(supplies))),
        })
    return projects


DIY_PROJECTS = _parse()


def get_recommendations(materials, difficulty=None, max_minutes=None, purpose=None):
    have = set(materials)
    results = []
    for p in DIY_PROJECTS:
        matched = have & set(p["materials"])
        if not matched:
            continue
        if difficulty and p["difficulty"] != difficulty:
            continue
        if max_minutes and p["minutes"] > max_minutes:
            continue
        if purpose and p["purpose"] != purpose:
            continue
        results.append({
            **p,
            "compatibility": round(100 * len(matched) / len(p["materials"])),
            "missing": [m for m in p["materials"] if m not in have],
        })
    return sorted(results, key=lambda p: (-p["compatibility"], -p["eco_score"]))