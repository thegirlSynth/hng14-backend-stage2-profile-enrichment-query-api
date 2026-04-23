from services.mappings import AGE_GROUP_KEYWORDS, AGE_KEYWORDS, COUNTRY_MAP, GENDER_KEYWORDS
import difflib


def match_countries(query: str):
    words = query.lower().split()
    country_names = list(COUNTRY_MAP.keys())

    matches = set()

    # Single-word matching
    for word in words:
        match = difflib.get_close_matches(word, country_names, n=1, cutoff=0.8)
        if match:
            matches.add(COUNTRY_MAP[match[0]])

    # Two-word matching (for "south africa")
    for i in range(len(words) - 1):
        phrase = f"{words[i]} {words[i+1]}"
        match = difflib.get_close_matches(phrase, country_names, n=1, cutoff=0.8)
        if match:
            matches.add(COUNTRY_MAP[match[0]])

    return matches


def parse_query(q: str):
    q = q.lower()
    filters = {}

    words = q.split()

    # Gender
    genders = set()

    for word in words:
        if word in GENDER_KEYWORDS:
            genders.add(GENDER_KEYWORDS[word])

    if genders:
        filters["gender"] = list(genders)

    # Age keyword (young)
    for key, (min_a, max_a) in AGE_KEYWORDS.items():
        if key in q:
            filters["min_age"] = min_a
            filters["max_age"] = max_a

    # Age group
    for word in words:
        if word in AGE_GROUP_KEYWORDS:
            filters["age_group"] = AGE_GROUP_KEYWORDS[word]

    # "above X"
    if "above" in words:
        idx = words.index("above")
        if idx + 1 < len(words) and words[idx + 1].isdigit():
            filters["min_age"] = int(words[idx + 1]) + 1

    # "below X"
    if "below" in words:
        idx = words.index("below")
        if idx + 1 < len(words) and words[idx + 1].isdigit():
            filters["max_age"] = int(words[idx + 1]) - 1

    # Country detection (multi-word safe)
    countries = set()

    for country_name, code in COUNTRY_MAP.items():
        if country_name in q:
            countries.add(code)

    # include fuzzy matching even if some other country was found
    fuzzy_match = match_countries(q)
    if fuzzy_match:
        countries.update(fuzzy_match)

    if countries:
        filters["country_id"] = list(countries)

    if not filters:
        raise ValueError("Unable to interpret query")

    return filters
