"""Binary market data message protocol."""

import struct
from dataclasses import dataclass

MESSAGE_STRUCT = struct.Struct("!QQII")
MESSAGE_SIZE = MESSAGE_STRUCT.size


@dataclass(frozen=True)
class MarketEvent:
    """Represent a synthetic market trade."""

    sequence: int
    timestamp_ns: int
    price_ticks: int
    quantity: int

def encode_message(event: MarketEvent) -> bytes:
    """Serialize a market event."""
    return MESSAGE_STRUCT.pack(
        event.sequence,
        event.timestamp_ns,
        event.price_ticks,
        event.quantity,
    )

def decode_message(data: bytes) -> MarketEvent:
    sequence, timestamp_ns, price_ticks, quantity = MESSAGE_STRUCT.unpack(data)

    if len(data) != MESSAGE_SIZE:
        raise ValueError(
            f"Expected {MESSAGE_SIZE} bytes, received {len(data)}."
        )
    
    return MarketEvent(
        sequence=sequence,
        timestamp_ns=timestamp_ns,
        price_ticks=price_ticks,
        quantity=quantity,
    )