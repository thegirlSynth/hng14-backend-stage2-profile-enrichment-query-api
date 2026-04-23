import pycountry

COUNTRY_MAP = {
    country.name.lower(): country.alpha_2
    for country in pycountry.countries
}

GENDER_KEYWORDS = {
    "male": "male",
    "males": "male",
    "female": "female",
    "females": "female",
    "guy": "male",
    "guys": "male",
}

AGE_GROUP_KEYWORDS = {
    "child": "child",
    "children": "child",
    "teen": "teenager",
    "teenager": "teenager",
    "teenagers": "teenager",
    "adult": "adult",
    "adults": "adult",
    "senior": "senior",
    "seniors": "senior",
}

AGE_KEYWORDS = {
    "young": (16, 24),
}
