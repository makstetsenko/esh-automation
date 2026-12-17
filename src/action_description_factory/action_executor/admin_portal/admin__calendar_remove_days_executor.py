
import datetime

from playwright.sync_api import Page
from pydantic import BaseModel
from src.admin_portal.admin_platform_pages import home_page
from src.admin_portal.domain.calendar_school_type import CalendarSchoolType


class Args(BaseModel):
    days: list[datetime.date]
    calendar_type: CalendarSchoolType


def parse_args(args: dict | None):
    if args is None:
        raise ValueError("args is required")

    return Args.model_validate(args)


def execute(args: dict | None, page: Page) -> None:
    raise Exception("Not implemented yet: removing days from the calendar based on argsObj.days")
    
    argsObj = parse_args(args)
    
    if argsObj.calendar_type == CalendarSchoolType.HIGH_SCHOOL:
        home_page.go_to_high_schedule_page(page)

    if argsObj.calendar_type == CalendarSchoolType.JUNIOR:
        home_page.go_to_junior_schedule_page(page)

    if argsObj.calendar_type == CalendarSchoolType.INDIVIDUAL:
        home_page.go_to_individual_schedule_page(page)


    # TODO to complete the implementation of removing days from the calendar based on argsObj.days
    