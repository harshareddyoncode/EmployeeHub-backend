
import httpx


async def get_external_user():

    url = "https://jsonplaceholder.typicode.com/users/1"

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:

            response = await client.get(url)

            response.raise_for_status()

            return response.json()

    except httpx.TimeoutException:
        print("External API timed out")

    except httpx.HTTPStatusError as error:
        print("External API returned an error:", error.response.status_code)

    except httpx.RequestError:
        print("Could not connect to external API")

    return None
