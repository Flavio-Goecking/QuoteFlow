from urllib.parse import quote

import requests


class PostalCodeNotFound(Exception):
    pass


class PostalCodeServiceUnavailable(Exception):
    pass


def find_location(country_code, postal_code):
    country_code = country_code.strip().upper()
    postal_code = postal_code.strip()

    safe_country = quote(country_code)
    safe_postal_code = quote(postal_code)

    url = (
        f"https://api.zippopotam.us/"
        f"{safe_country}/{safe_postal_code}"
    )

    try:
        response = requests.get(url, timeout=5)
    except requests.RequestException as error:
        raise PostalCodeServiceUnavailable() from error

    if response.status_code == 404:
        raise PostalCodeNotFound()

    if not response.ok:
        raise PostalCodeServiceUnavailable()

    data = response.json()
    places = data.get("places", [])

    if not places:
        raise PostalCodeNotFound()

    place = places[0]

    return {
        "country_code": data.get("country abbreviation", country_code),
        "country": data.get("country"),
        "postal_code": data.get("post code", postal_code),
        "city": place.get("place name"),
        "state": place.get("state"),
        "state_code": place.get("state abbreviation")
    }