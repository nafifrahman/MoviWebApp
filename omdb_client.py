import os

import requests


class MovieLookupError(Exception):
    pass


def fetch_movie(title):
    api_key = os.getenv("OMDB_API_KEY")
    if not api_key:
        raise MovieLookupError("OMDb is not configured.")

    try:
        response = requests.get(
            "https://www.omdbapi.com/",
            params={"apikey": api_key, "t": title, "type": "movie"},
            timeout=8,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        raise MovieLookupError(
            "Could not retrieve movie information from OMDb."
        ) from None

    if data.get("Response") != "True":
        raise MovieLookupError(data.get("Error") or "Movie lookup failed.")

    return data