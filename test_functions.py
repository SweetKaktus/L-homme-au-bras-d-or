from unittest.mock import MagicMock, patch

import pytest

import functions_for_display


def test_time_sleep_between_lines():
    with patch("time.sleep") as mock_sleep:
        functions_for_display.time_sleep_between_lines()
        mock_sleep.assert_called_once_with(functions_for_display.time_between_lines)


def test_print_letters_slowly(capsys):
    with patch("time.sleep"):
        functions_for_display.print_letters_slowly("abc")
        captured = capsys.readouterr()
        assert captured.out == "abc\n"


def test_print_letters_slowly_for_game_instructions(capsys):
    with patch("time.sleep"):
        functions_for_display.print_letters_slowly_for_game_instructions("def")
        captured = capsys.readouterr()
        assert captured.out == "def\n"


def test_clear():
    with patch("os.system") as mock_system:
        functions_for_display.clear()
        mock_system.assert_called_once()
