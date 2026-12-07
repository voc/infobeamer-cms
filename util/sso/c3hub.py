from flask import current_app as app
from requests import get

from conf import CONFIG


def get_c3hub_userid(userinfo_json):
    return "c3hub:{}".format(userinfo_json["id"])


def get_c3hub_username(userinfo_json):
    return "{} at 40C3".format(userinfo_json["username"])


def check_c3hub_allowed_login(userinfo_json):
    # TODO check user age here
    return True


def c3hub_badge_after_confirm(asset):
    url = CONFIG.get("oauth2_providers/c3hub/badge_claim_url", None)
    if not url:
        return

    userid = asset.userid[len("c3hub:") :]
    try:
        r = get(
            url.format(userid=userid),
            timeout=5,
        )
        r.raise_for_status()
    except Exception as e:  # noqa: BLE001
        app.logger.error(
            f"Failed to get badge for {asset.userid} ({asset.username!r}): {e!r}"
        )
