from flask import current_app as app
from requests import get

from conf import CONFIG


def get_c3hub_userid(userinfo_json):
    return "c3hub:{}".format(userinfo_json["sub"])


def get_c3hub_username(userinfo_json):
    return "{} at 40C3".format(userinfo_json["username"])


def check_c3hub_allowed_login(userinfo_json):
    # TODO check user age here
    return True


def check_c3hub_no_limit(userinfo_json):
    return userinfo_json.get('uffd_linked', False) is True


def c3hub_badge_after_confirm(asset):
    if "badge_claim_url" not in CONFIG["oauth2_providers"]["c3hub"]:
        return

    userid = asset.userid[len("c3hub:") :]
    try:
        r = get(
            CONFIG["oauth2_providers"]["c3hub"]["badge_claim_url"].format(
                userid=userid
            ),
            timeout=5,
        )
        r.raise_for_status()
    except Exception as e:
        app.logger.error(
            f"Failed to get badge for {asset.userid} ({asset.username!r}): {e!r}"
        )
