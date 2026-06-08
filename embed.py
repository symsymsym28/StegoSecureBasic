# Embedding implementation module
"""
embed.py

Secure message embedding.
"""

import hashlib
import random

import numpy as np

from crypto_utils import encrypt_message

from image_utils import (
    bytes_to_bits,
    int_to_header,
    calculate_capacity,
    total_slots,
    slot_to_position
)

from exceptions import (
    ImageCapacityError
)

from logger import logger


# =====================================================
# POSITION GENERATOR
# =====================================================

def generate_positions(
        slot_count: int,
        password: str
):
    """
    Deterministic password-based shuffle.
    """

    seed = int(
        hashlib.sha256(
            password.encode()
        ).hexdigest(),
        16
    )

    rng = random.Random(seed)

    positions = list(
        range(slot_count)
    )

    rng.shuffle(
        positions
    )

    return positions


# =====================================================
# LSB MATCHING
# =====================================================

def lsb_match(
        value: int,
        target_bit: int,
        rng
):
    """
    Statistical improvement over
    plain LSB replacement.
    """

    value = int(value)

    current_bit = value & 1

    if current_bit == target_bit:
        return value

    if value == 0:
        return 1

    if value == 255:
        return 254

    if rng.choice(
            [True, False]
    ):
        return value + 1

    return value - 1


# =====================================================
# CREATE PAYLOAD
# =====================================================

def build_payload(
        message: str,
        password: str
):
    """
    Creates payload.

    [4-byte length]
    [encrypted bytes]
    """

    encrypted = encrypt_message(
        message,
        password
    )

    header = int_to_header(
        len(encrypted)
    )

    return header + encrypted


# =====================================================
# EMBED
# =====================================================

def embed_message(
        image_array: np.ndarray,
        secret_message: str,
        password: str
):
    """
    Main embedding function.
    """

    logger.info(
        "Embedding started."
    )

    payload = build_payload(
        secret_message,
        password
    )

    payload_bits = bytes_to_bits(
        payload
    )

    capacity = calculate_capacity(
        image_array
    )

    if len(payload_bits) > capacity:

        raise ImageCapacityError(
            f"Need {len(payload_bits)} bits "
            f"but image only supports "
            f"{capacity} bits."
        )

    stego = image_array.copy()

    slot_count = total_slots(
        image_array
    )

    positions = generate_positions(
        slot_count,
        password
    )

    seed = int(
        hashlib.sha256(
            password.encode()
        ).hexdigest(),
        16
    )

    rng = random.Random(
        seed
    )

    width = image_array.shape[1]

    modified = []

    for index, bit in enumerate(
            payload_bits
    ):

        slot = positions[index]

        row, col, channel = (
            slot_to_position(
                slot,
                width
            )
        )

        old_value = int(
            stego[row, col, channel]
        )

        new_value = lsb_match(
            old_value,
            bit,
            rng
        )

        stego[
            row,
            col,
            channel
        ] = new_value

        if old_value != new_value:

            modified.append(
                (
                    row,
                    col,
                    channel
                )
            )

    logger.info(
        "Embedding completed."
    )

    return (
    stego,
    modified,
    len(payload_bits),
    payload_bits
    )   