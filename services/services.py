import httpx


async def get_gender_data(name: str):
    async with httpx.AsyncClient() as client:
        res = await client.get(f"https://api.genderize.io?name={name}")
        data = res.json()

        if data.get("gender") is None or data.get("count") == 0:
            raise Exception("Genderize returned an invalid response")

        return data


async def get_age_data(name: str):
    async with httpx.AsyncClient() as client:
        res = await client.get(f"https://api.agify.io?name={name}")
        data = res.json()

        if data.get("age") is None:
            raise Exception("Agify returned an invalid response")

        return data


async def get_nationality_data(name: str):
    async with httpx.AsyncClient() as client:
        res = await client.get(f"https://api.nationalize.io?name={name}")
        data = res.json()

        if not data.get("country"):
            raise Exception("Nationalize returned an invalid response")

        return data


def classify_age(age: int) -> str:
    if age <= 12:
        return "child"
    elif age <= 19:
        return "teenager"
    elif age <= 59:
        return "adult"
    return "senior"


def get_top_country(countries: list):
    return max(countries, key=lambda x: x["probability"])
