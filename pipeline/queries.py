QUERIES = {
    # ── Core: muscle building ──────────────────────────────────
    "protein_hypertrophy": (
        '"Dietary Proteins"[MeSH] AND "Muscle, Skeletal"[MeSH] '
        'AND ("randomized controlled trial"[pt] OR "meta-analysis"[pt]) '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
    "leucine_mps": (
        '"Leucine"[MeSH] AND "Muscle Proteins"[MeSH] '
        'AND "humans"[MeSH] AND hasabstract AND "english"[lang]'
    ),
    "resistance_training_hypertrophy": (
        '"Resistance Training"[MeSH] AND "Muscle, Skeletal"[MeSH] '
        'AND ("randomized controlled trial"[pt] OR "meta-analysis"[pt]) '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),

    # ── Core: fat loss ─────────────────────────────────────────
    "caloric_restriction_fat_loss": (
        '"Caloric Restriction"[MeSH] AND "Body Composition"[MeSH] '
        'AND ("randomized controlled trial"[pt] OR "meta-analysis"[pt]) '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
    "intermittent_fasting_body_comp": (
        '"Fasting"[MeSH] AND "Body Composition"[MeSH] '
        'AND ("randomized controlled trial"[pt] OR "meta-analysis"[pt]) '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
    "cardio_fat_loss": (
        '"Exercise"[MeSH] AND "Adipose Tissue"[MeSH] '
        'AND ("randomized controlled trial"[pt] OR "meta-analysis"[pt]) '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),

    # ── Core: body recomposition ───────────────────────────────
    "recomposition_simultaneous": (
        '"Body Composition"[MeSH] AND "Resistance Training"[MeSH] '
        'AND "Dietary Proteins"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
    "protein_fat_loss_preservation": (
        '"Dietary Proteins"[MeSH] AND "Muscle, Skeletal"[MeSH] '
        'AND "Weight Loss"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),

    # ── Supporting: hormones & metabolism ─────────────────────
    "testosterone_body_composition": (
        '"Testosterone"[MeSH] AND "Body Composition"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
    "insulin_sensitivity_muscle": (
        '"Insulin Resistance"[MeSH] AND "Muscle, Skeletal"[MeSH] '
        'AND "Exercise"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),

    # ── Supporting: supplements ────────────────────────────────
    "creatine_body_composition": (
        '"Creatine"[MeSH] AND "Body Composition"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
    "protein_timing": (
        '"Dietary Proteins"[MeSH] AND "Muscle, Skeletal"[MeSH] '
        'AND "Time Factors"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),

    # ── Supporting: sleep & recovery ──────────────────────────
    "sleep_body_composition": (
        '"Sleep"[MeSH] AND "Body Composition"[MeSH] '
        'AND "humans"[MeSH] AND "english"[lang] AND hasabstract'
    ),
}

# How many papers to fetch per query
FETCH_LIMITS = {
    "protein_hypertrophy":            80,
    "leucine_mps":                    40,
    "resistance_training_hypertrophy":80,
    "caloric_restriction_fat_loss":   60,
    "intermittent_fasting_body_comp": 60,
    "cardio_fat_loss":                50,
    "recomposition_simultaneous":     60,
    "protein_fat_loss_preservation":  60,
    "testosterone_body_composition":  30,
    "insulin_sensitivity_muscle":     30,
    "creatine_body_composition":      40,
    "protein_timing":                 40,
    "sleep_body_composition":         30,
}