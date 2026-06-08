"""
image_utils.py

Handles:
- Image validation
- Image loading
- Image saving
- Capacity calculation
- Bit/byte conversion helpers
"""

import os
from typing import List

import numpy as np
from PIL import Image

from config import SUPPORTED_FORMATS
from exceptions import UnsupportedImageFormatError


# =====================================================
# IMAGE VALIDATION
# =====================================================

def validate_image(image_path: str) -> None:
    """
    Ensures image format is supported.
    """

    extension = os.path.splitext(
        image_path
    )[1].lower()

    if extension not in SUPPORTED_FORMATS:

        raise UnsupportedImageFormatError(
            f"Unsupported image format: {extension}"
        )


# =====================================================
# LOAD IMAGE
# =====================================================

def load_image(
        image_path: str
) -> np.ndarray:
    """
    Loads image and converts to RGB.
    """

    validate_image(image_path)

    image = Image.open(image_path)

    image = image.convert(
        "RGB"
    )

    return np.array(
        image,
        dtype=np.uint8
    )


# =====================================================
# SAVE IMAGE
# =====================================================

def save_image(
        image_array: np.ndarray,
        output_path: str
) -> None:
    """
    Saves image array.
    """

    image = Image.fromarray(
        image_array.astype(
            np.uint8
        )
    )

    image.save(
        output_path
    )


# =====================================================
# CAPACITY
# =====================================================

def calculate_capacity(
        image_array: np.ndarray
) -> int:
    """
    Returns total number of embeddable bits.
    """

    rows, cols, channels = (
        image_array.shape
    )

    return (
        rows *
        cols *
        channels
    )


# =====================================================
# IMAGE INFO
# =====================================================

def image_info(
        image_array: np.ndarray
) -> dict:
    """
    Returns image metadata.
    """

    rows, cols, channels = (
        image_array.shape
    )

    return {
        "width": cols,
        "height": rows,
        "channels": channels,
        "capacity_bits":
            calculate_capacity(
                image_array
            )
    }


# =====================================================
# BYTES -> BITS
# =====================================================

def bytes_to_bits(
        data: bytes
) -> List[int]:
    """
    Converts bytes into bit list.
    """

    bits = []

    for byte in data:

        bits.extend(
            int(bit)
            for bit in format(
                byte,
                "08b"
            )
        )

    return bits


# =====================================================
# BITS -> BYTES
# =====================================================

def bits_to_bytes(
        bits: List[int]
) -> bytes:
    """
    Converts bit list into bytes.
    """

    output = bytearray()

    for i in range(
            0,
            len(bits),
            8
    ):

        chunk = bits[i:i + 8]

        if len(chunk) < 8:
            break

        byte = int(
            ''.join(
                map(
                    str,
                    chunk
                )
            ),
            2
        )

        output.append(
            byte
        )

    return bytes(
        output
    )


# =====================================================
# HEADER UTILITIES
# =====================================================

def int_to_header(
        value: int
) -> bytes:
    """
    Converts payload length
    to 4-byte header.
    """

    return value.to_bytes(
        4,
        "big"
    )


def header_to_int(
        header: bytes
) -> int:
    """
    Converts 4-byte header
    back to integer.
    """

    return int.from_bytes(
        header,
        "big"
    )


# =====================================================
# PIXEL POSITION HELPERS
# =====================================================

def total_slots(
        image_array: np.ndarray
) -> int:
    """
    Total RGB values available.
    """

    rows, cols, channels = (
        image_array.shape
    )

    return (
        rows *
        cols *
        channels
    )


def slot_to_position(
        slot: int,
        width: int
):
    """
    Converts linear slot
    into row/col/channel.
    """

    pixel_index = slot // 3

    channel = slot % 3

    row = pixel_index // width

    col = pixel_index % width

    return (
        row,
        col,
        channel
    )


# =====================================================
# DEBUG HELPERS
# =====================================================

def print_image_stats(
        image_array: np.ndarray
):
    """
    Prints useful information.
    """

    info = image_info(
        image_array
    )

    print("\nIMAGE INFO")

    print(
        f"Width: {info['width']}"
    )

    print(
        f"Height: {info['height']}"
    )

    print(
        f"Channels: {info['channels']}"
    )

    print(
        f"Capacity(bits): "
        f"{info['capacity_bits']}"
    )

    print(
        f"Capacity(bytes): "
        f"{info['capacity_bits']//8}"
    )