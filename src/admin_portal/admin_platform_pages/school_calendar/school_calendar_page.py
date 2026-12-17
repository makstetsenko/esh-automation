import datetime
import re

from playwright.sync_api import Locator, Page

from src.admin_portal.admin_platform_pages import remove_calendar_confirmation_popup
from src import shared_actions


def click_on_generate_week(page: Page):
    link = page.get_by_role("link", name="Сформувати тиждень")
    shared_actions.wait_for_visible(link)

    link.click()
    shared_actions.wait_network_idle(page)


def get_current_week_sequence_number(page: Page) -> int:
    calendar_heading = page.get_by_role("heading", name=re.compile(r"Тиждень"))
    shared_actions.wait_for_visible(calendar_heading)

    calendar_heading_text = calendar_heading.inner_text().strip()

    return int(calendar_heading_text.split()[1])


def click_on_next_week_link(page: Page):
    calendar_heading = page.get_by_role("heading", name=re.compile(r"Тиждень"))
    shared_actions.wait_for_visible(calendar_heading)

    next_week_link = calendar_heading.get_by_role("link").nth(1)
    next_week_link.click()
    shared_actions.wait_network_idle(page)


def click_on_previous_week_link(page: Page):
    calendar_heading = page.get_by_role("heading", name=re.compile(r"Тиждень"))
    shared_actions.wait_for_visible(calendar_heading)

    next_week_link = calendar_heading.get_by_role("link").nth(0)
    next_week_link.click()
    shared_actions.wait_network_idle(page)


def click_on_remove_week_link(page: Page):
    link = page.get_by_role("link", name="Видалити тиждень")
    shared_actions.wait_for_visible(link)

    link.click()

    remove_calendar_confirmation_popup.confirm_week_remove(page)

    shared_actions.wait_network_idle(page)


def get_dates_of_current_week(page: Page) -> list[datetime.date]:
    links = page.get_by_role("link", name=re.compile(r"\d{4}-\d{2}-\d{2}")).all()
    
    dates = []
    
    for l in links:
        date_str = l.inner_text().strip()
        date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        dates.append(date)

    return dates


def get_classes_links_of_current_week(page: Page) -> list[Locator]:
    return page.get_by_role("link", name=re.compile(r"\d{1,2}\-[АБВГД]")).all()

def get_dropdown_for_class(page: Page, class_name_link_locator: Locator) -> Locator:
    return class_name_link_locator.locator("..").locator("..").locator(".list-icons > .dropdown > .list-icons-item")

def click_on_remove_class_date_button(page: Page):
    btn = page.get_by_role("link", name=" Видалити день")
    btn.click()
    
    shared_actions.wait_network_idle(page)
    shared_actions.wait(page, 250)
    