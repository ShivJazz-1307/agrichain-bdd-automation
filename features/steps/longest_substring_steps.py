"""Step definitions: glue between Gherkin lines and page objects."""
from behave import given, when, then

from pages.input_page import InputPage
from pages.result_page import ResultPage
from utils.longest_substring import length_of_longest_substring


@given("the user is on the input page")
def step_open_input_page(context):
    context.input_page = InputPage(context.driver, context.config_data)
    context.result_page = ResultPage(context.driver, context.config_data)
    context.input_page.load()


@when('the user enters "{text}" in the input field')
def step_enter_text(context, text):
    context.entered_text = text
    context.input_page.enter_string(text)


@when("the user clicks the Submit button")
def step_click_submit(context):
    context.input_page.click_submit()


@when("the user clicks the Back to Home button")
def step_click_back(context):
    context.result_page.wait_until_loaded()
    context.result_page.click_back_to_home()


@then("the user is taken to the result page")
def step_on_result_page(context):
    context.result_page.wait_until_loaded()


@then("the user is taken to the input page")
def step_on_input_page(context):
    context.input_page.wait_until_loaded()


@then('the output label is "{label}"')
def step_check_label(context, label):
    actual = context.result_page.get_output_label()
    assert actual == label, f"Expected label '{label}', got '{actual}'"


@then("the output value is {expected:d}")
def step_check_output(context, expected):
    # Guard against wrong test data using the Problem 1 solution
    oracle = length_of_longest_substring(context.entered_text)
    assert oracle == expected, f"Bad test data: '{context.entered_text}' should be {oracle}"

    actual = context.result_page.get_output_value()
    assert actual == expected, f"Expected {expected}, got {actual}"


@then("the input field is empty")
def step_input_empty(context):
    value = context.input_page.get_input_value()
    assert value == "", f"Expected empty input, got '{value}'"
