
import json
import re
import requests


class GamesKinboError(Exception):
    """Raised when GamesKinbo checker requests fail."""
    pass


class GamesKinbo:
    BASE_URL = "https://gameskinbo.com"

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json",
            "Origin": self.BASE_URL,
            "Referer": (
                self.BASE_URL + "/free_fire_id_checker"
            ),
        })

    def _request_json(self, method, endpoint, **kwargs):
        """Send a request and safely decode its JSON response."""

        try:
            response = self.session.request(
                method,
                self.BASE_URL + endpoint,
                timeout=50,
                **kwargs
            )
        except requests.RequestException as error:
            raise GamesKinboError(
                f"Network error: {error}"
            )

        try:
            data = response.json()
        except ValueError:
            raise GamesKinboError(
                f"Invalid server response (HTTP {response.status_code})"
            )

        if not response.ok:
            message = data.get("error", "Request failed")
            raise GamesKinboError(
                f"HTTP {response.status_code}: {message}"
            )

        return data

    def get_csrf_token(self):
        """Step 1: Obtain a fresh CSRF token."""

        data = self._request_json(
            "GET",
            "/api/csrf-token",
            headers={"Cache-Control": "no-cache"}
        )

        if not data.get("success") or not data.get("csrfToken"):
            raise GamesKinboError("Could not obtain CSRF token")

        return data["csrfToken"]

    def create_checker_session(self, uid, csrf):
        """Step 2: Authorize the UID checker request."""

        headers = {
            "Content-Type": "application/json",
            "x-api-client": "gameskinbo-web",
            "x-csrf-token": csrf,
        }

        data = self._request_json(
            "POST",
            "/api/ff_id_checker/session",
            headers=headers,
            json={"uid": uid}
        )

        token = data.get("token")

        if not token:
            raise GamesKinboError(
                "Checker session token was not returned"
            )

        return token

    def check_player(self, uid):
        """Step 3: Retrieve Free Fire player information."""

        uid = str(uid).strip()

        if not re.fullmatch(r"\d+", uid):
            raise ValueError("UID must contain numbers only")

        # Step 1
        csrf = self.get_csrf_token()

        # Step 2
        session_token = self.create_checker_session(
            uid,
            csrf
        )

        # Step 3
        headers = {
            "Content-Type": "application/json",
            "x-api-client": "gameskinbo-web",
            "x-csrf-token": csrf,
            "x-ff-id-checker-token": session_token,
        }

        data = self._request_json(
            "POST",
            "/api/ff_id_checker",
            headers=headers,
            json={"uid": uid}
        )

        # Parse the nested raw account data when available.
        raw_data = data.get("raw_data")

        if isinstance(raw_data, str):
            try:
                data["raw_data_parsed"] = json.loads(raw_data)
            except json.JSONDecodeError:
                data["raw_data_parsed"] = None

        return data

    def close(self):
        self.session.close()


def get_player(uid):
    """Simple function for integration into other files."""

    checker = GamesKinbo()

    try:
        return checker.check_player(uid)
    finally:
        checker.close()


if __name__ == "__main__":
    uid = input("Enter Free Fire UID: ").strip()

    try:
        player = get_player(uid)

        print("\n========== PLAYER INFORMATION ==========")

        print("UID:", player.get("uid"))
        print("Name:", player.get("name"))
        print("Level:", player.get("level"))
        print("Region:", player.get("region"))
        print("Likes:", player.get("likes"))
        print("Prime Level:", player.get("prime_level"))
        print("Guild:", player.get("guild_name"))
        print("Guild ID:", player.get("guild_id"))
        print("Guild Leader:", player.get("guild_leader_name"))
        print("Pet Level:", player.get("pet_level"))
        print("Credit Score:", player.get("credit_score"))

        print("\n========== FULL JSON RESPONSE ==========")
        print(json.dumps(
            player,
            indent=2,
            ensure_ascii=False
        ))

    except (GamesKinboError, ValueError) as error:
        print("\nERROR:", error)
