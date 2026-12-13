"""Unit tests for the binary market data protocol."""

import pytest

from feedguard.protocol import (
    MESSAGE_SIZE,
    MarketEvent,
    decode_message,
    encode_message,
)

SAMPLE_EVENT = MarketEvent(1, 1000, 15025, 100)

SAMPLE_BYTES = bytes.fromhex(
    "0000000000000001"
    "00000000000003e8"
    "00003ab1"
    "00000064"
)


def test_message_size() -> None:
    assert MESSAGE_SIZE == 24


def test_encode_message() -> None:
    assert encode_message(SAMPLE_EVENT) == SAMPLE_BYTES


def test_decode_message() -> None:
    assert decode_message(SAMPLE_BYTES) == SAMPLE_EVENT


def test_round_trip() -> None:
    assert decode_message(encode_message(SAMPLE_EVENT)) == SAMPLE_EVENT


@pytest.mark.parametrize(
    "data",
    [b"", b"\x00" * 23, b"\x00" * 25],
)
def test_invalid_message_size(data: bytes) -> None:
    with pytest.raises(ValueError):
        decode_message(data)