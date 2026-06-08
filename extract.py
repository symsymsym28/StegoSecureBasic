# Extraction implementation module
"""
extract.py

Secure payload extraction.
"""

import hashlib
import random

from crypto_utils import (
    decrypt_message
)

from image_utils import (
    bits_to_bytes,
    slot_to_position,
    header_to_int,
    total_slots
)

from exceptions import (
    AuthenticationError,
    PayloadExtractionError
)

from logger import logger


# =====================================================
# POSITION GENERATOR
# =====================================================

def generate_positions(
        slot_count,
        password
):

    seed = int(
        hashlib.sha256(
            password.encode()
        ).hexdigest(),
        16
    )

    rng = random.Random(
        seed
    )

    positions = list(
        range(slot_count)
    )

    rng.shuffle(
        positions
    )

    return positions


# =====================================================
# EXTRACT BITS
# =====================================================

def extract_bits(
        image_array,
        password
):

    slot_count = total_slots(
        image_array
    )

    positions = generate_positions(
        slot_count,
        password
    )

    width = image_array.shape[1]

    bits = []

    for slot in positions:

        row, col, channel = (
            slot_to_position(
                slot,
                width
            )
        )

        bit = (
            image_array[
                row,
                col,
                channel
            ] & 1
        )

        bits.append(
            int(bit)
        )

    return bits


# =====================================================
# EXTRACT MESSAGE
# =====================================================

def extract_message(
        image_array,
        password
):

    logger.info(
        "Extraction started."
    )

    bits = extract_bits(
        image_array,
        password
    )

    # -----------------------------
    # Read Header
    # -----------------------------

    header_bits = bits[:32]

    header_bytes = bits_to_bytes(
        header_bits
    )

    payload_length = (
        header_to_int(
            header_bytes
        )
    )

    if payload_length <= 0:

        raise PayloadExtractionError(
            "Invalid payload length."
        )

    required_bits = (
        payload_length + 4
    ) * 8

    payload_bits = bits[
        :required_bits
    ]

    payload_bytes = (
        bits_to_bytes(
            payload_bits
        )
    )

    encrypted_payload = (
        payload_bytes[4:]
    )

    try:

        message = decrypt_message(
            encrypted_payload,
            password
        )

    except Exception as exc:

        raise AuthenticationError(
            "Wrong password "
            "or corrupted image."
        ) from exc

    logger.info(
        "Extraction completed."
    )

    return message