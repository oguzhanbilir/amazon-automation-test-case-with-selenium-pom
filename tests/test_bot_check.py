from bot_check import is_bot_wall


def test_captcha_page_is_a_bot_wall():
    page = "<html><body><form action='/errors/validateCaptcha'></form></body></html>"
    assert is_bot_wall(page, search_box_present=True) is True


def test_missing_search_box_is_a_bot_wall():
    page = "<html><body><div id='nav-logo'></div></body></html>"
    assert is_bot_wall(page, search_box_present=False) is True


def test_normal_home_is_not_a_bot_wall():
    page = '<html><body><input id="twotabsearchtextbox" /></body></html>'
    assert is_bot_wall(page, search_box_present=True) is False
