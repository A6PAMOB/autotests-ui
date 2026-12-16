import pytest
from playwright.sync_api import Page, expect


@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list(chromium_page_with_state: Page):
    chromium_page_with_state.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses")

    header_cources = chromium_page_with_state.get_by_test_id("courses-list-toolbar-title-text")
    expect(header_cources).to_be_visible()
    expect(header_cources).to_have_text("Courses")

    empty_view_icon = chromium_page_with_state.get_by_test_id("courses-list-empty-view-icon")
    expect(empty_view_icon).to_be_visible()

    empty_result_title = chromium_page_with_state.get_by_test_id("courses-list-empty-view-title-text")
    expect(empty_result_title).to_be_visible()
    expect(empty_result_title).to_have_text("There is no results")

    empty_result_description = chromium_page_with_state.get_by_test_id("courses-list-empty-view-description-text")
    expect(empty_result_description).to_be_visible()
    expect(empty_result_description).to_have_text("Results from the load test pipeline will be displayed here")
