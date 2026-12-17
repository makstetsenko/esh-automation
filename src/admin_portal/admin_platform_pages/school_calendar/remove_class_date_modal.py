
from playwright.sync_api import Locator, Page

from src import shared_actions


def get_modal(page: Page) -> Locator:
    modal = page.get_by_role("heading", name="Видалити день?").locator("..").locator("..")
    shared_actions.wait_for_visible(modal)
    shared_actions.wait_network_idle(page)
    shared_actions.wait(page, 250)

    return modal


def click_on_yes_button(modal: Locator):
    yes_button = modal.get_by_role("button", name="Так")
    shared_actions.wait_for_visible(yes_button)

    yes_button.click()
    shared_actions.wait_network_idle(modal.page)
    shared_actions.wait(modal.page, 250)
    