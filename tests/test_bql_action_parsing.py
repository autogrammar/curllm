"""Characterization tests for captcha.playwright_bql_framework._parse_actions_from_llm."""
import pytest

from captcha.playwright_bql_framework import _parse_actions_from_llm as parse


@pytest.mark.parametrize("value", [None, 42, {"action": "click"}, b"[]"])
def test_non_text_input_yields_empty_list(value):
    assert parse(value) == []


def test_list_is_returned_unchanged():
    actions = [{"action": "click", "selector": "#go"}]
    assert parse(actions) is actions


def test_plain_json_array():
    assert parse('[{"action": "fill", "value": "x"}]') == [{"action": "fill", "value": "x"}]


@pytest.mark.parametrize("fence", ["```json", "```"])
def test_code_fenced_array(fence):
    text = f'{fence}\n[{{"action": "click"}}]\n```'
    assert parse(text) == [{"action": "click"}]


def test_array_embedded_in_prose():
    text = 'Here is the plan:\n[{"action": "click", "selector": "button"}]\nDone.'
    assert parse(text) == [{"action": "click", "selector": "button"}]


def test_brackets_and_escaped_quotes_inside_strings_are_ignored():
    text = 'Note: "use [x] \\" here" then [{"action": "fill", "value": "a]b\\"c["}] end'
    assert parse(text) == [{"action": "fill", "value": 'a]b"c['}]


def test_nested_arrays_are_kept_whole():
    text = 'plan: [{"action": "seq", "steps": [1, [2, 3]]}]'
    assert parse(text) == [{"action": "seq", "steps": [1, [2, 3]]}]


def test_invalid_first_array_falls_through_to_next_valid_one():
    text = 'bad [1, 2,] then good [{"action": "wait"}]'
    assert parse(text) == [{"action": "wait"}]


@pytest.mark.parametrize("text", ['{"action": "click"}', "no json here", "[1, 2", "", "```\n```"])
def test_unparseable_or_non_array_yields_empty_list(text):
    assert parse(text) == []


def test_stray_closing_bracket_before_array():
    assert parse('] oops [{"action": "x"}]') == [{"action": "x"}]
