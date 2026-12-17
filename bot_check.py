"""Captcha / bot-wall decision with no Selenium dependency."""


def is_bot_wall(page_source: str, search_box_present: bool) -> bool:
    """True when the page is a captcha wall or the home search box is missing."""
    source = page_source or ""
    return "validateCaptcha" in source or not search_box_present
