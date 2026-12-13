
DIY_PROJECTS = [
    {
        "name": "Plastic Bottle Planter",
        "materials": ["plastic"],
        "difficulty": "Easy",
        "time": "20 minutes",
        "purpose": "Home Decoration",
        "description": "Transform an empty plastic bottle into a small plant pot."
    },
    {
        "name": "Cardboard Desk Organizer",
        "materials": ["cardboard"],
        "difficulty": "Easy",
        "time": "30 minutes",
        "purpose": "Organization",
        "description": "Reuse cardboard to create a desk organizer."
    },
    {
        "name": "Glass Bottle Vase",
        "materials": ["glass"],
        "difficulty": "Medium",
        "time": "40 minutes",
        "purpose": "Home Decoration",
        "description": "Turn a clean glass bottle into a decorative vase."
    },
    {
        "name": "Metal Can Pencil Holder",
        "materials": ["metal"],
        "difficulty": "Easy",
        "time": "25 minutes",
        "purpose": "Organization",
        "description": "Convert a clean metal can into a pencil holder. Cover sharp edges safely."
    },
    {
        "name": "Paper Gift Bag",
        "materials": ["paper"],
        "difficulty": "Easy",
        "time": "15 minutes",
        "purpose": "Gift Packaging",
        "description": "Reuse paper to make a handmade gift bag."
    },
    {
        "name": "Fabric Tote Bag",
        "materials": ["fabric_textiles"],
        "difficulty": "Medium",
        "time": "60 minutes",
        "purpose": "Reusable Accessories",
        "description": "Reuse old fabric to create a simple tote bag."
    }
]


def get_recommendations(materials):

    materials = set(materials)

    results = []

    for project in DIY_PROJECTS:

        required = set(project["materials"])

        matched = materials.intersection(required)

        if matched:

            compatibility = (
                len(matched) / len(required)
            ) * 100

            results.append({
                **project,
                "compatibility": compatibility
            })

    return sorted(
        results,
        key=lambda x: x["compatibility"],
        reverse=True
    )
