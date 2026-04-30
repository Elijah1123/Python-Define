import pytest
from lib.function import (
    greet_programmer,
    greet,
    greet_with_default,
    add,
    halve
)


def test_greet_programmer(capsys):
    greet_programmer()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello, programmer!"


def test_greet(capsys):
    greet("Mzalendo")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello, Mzalendo!"


def test_greet_with_default_no_arg(capsys):
    greet_with_default()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello, programmer!"


def test_greet_with_default_with_arg(capsys):
    greet_with_default("Alex")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello, Alex!"


def test_add():
    assert add(4, 2) == 6
    assert add(-1, 1) == 0


def test_halve():
    assert halve(12) == 6
    assert halve(5) == 2.5