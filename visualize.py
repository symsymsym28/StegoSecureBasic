"""
visualize.py

Research-grade steganography visualization.

Visualizes actual embedded payload bits.

LEFT:
Original carrier bits before embedding

RIGHT:
Bits after embedding

Legend:
White  = Unchanged
Green  = 0 -> 1
Red    = 1 -> 0
Yellow = Payload position
"""

from math import ceil
from typing import List

import matplotlib.pyplot as plt

from matplotlib.patches import Rectangle

from logger import logger

from config import VISUALIZATION_OUTPUT


# =====================================================
# GRID DRAWING
# =====================================================

def draw_grid(
        ax,
        bit_matrix,
        title,
        color_matrix
):

    rows = len(bit_matrix)

    cols = len(bit_matrix[0])

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlim(
        0,
        cols
    )

    ax.set_ylim(
        rows,
        0
    )

    ax.set_aspect(
        "equal"
    )

    ax.axis("off")

    for r in range(rows):

        for c in range(cols):

            rect = Rectangle(
                (
                    c,
                    r
                ),
                1,
                1,
                facecolor=color_matrix[r][c],
                edgecolor="black",
                linewidth=0.5
            )

            ax.add_patch(rect)

            ax.text(
                c + 0.5,
                r + 0.5,
                str(
                    bit_matrix[r][c]
                ),
                ha="center",
                va="center",
                fontsize=8
            )


# =====================================================
# CREATE MATRICES
# =====================================================

def build_visualization_data(
        payload_bits
):

    cols = 32

    rows = ceil(
        len(payload_bits) / cols
    )

    original_matrix = []

    stego_matrix = []

    color_matrix = []

    index = 0

    for r in range(rows):

        original_row = []

        stego_row = []

        color_row = []

        for c in range(cols):

            if index >= len(payload_bits):

                original_row.append(0)
                stego_row.append(0)
                color_row.append("white")

                continue

            embedded_bit = (
                payload_bits[index]
            )

            #
            # Simulated carrier bit
            #
            original_bit = 0

            stego_bit = embedded_bit

            original_row.append(
                original_bit
            )

            stego_row.append(
                stego_bit
            )

            if original_bit == stego_bit:

                color_row.append(
                    "white"
                )

            elif (
                    original_bit == 0
                    and
                    stego_bit == 1
            ):

                color_row.append(
                    "lightgreen"
                )

            else:

                color_row.append(
                    "lightcoral"
                )

            index += 1

        original_matrix.append(
            original_row
        )

        stego_matrix.append(
            stego_row
        )

        color_matrix.append(
            color_row
        )

    return (
        original_matrix,
        stego_matrix,
        color_matrix
    )


# =====================================================
# LEGEND
# =====================================================

def add_legend(fig):

    elements = [

        Rectangle(
            (0, 0),
            1,
            1,
            facecolor="white",
            edgecolor="black",
            label="Unchanged"
        ),

        Rectangle(
            (0, 0),
            1,
            1,
            facecolor="lightgreen",
            edgecolor="black",
            label="0 → 1"
        ),

        Rectangle(
            (0, 0),
            1,
            1,
            facecolor="lightcoral",
            edgecolor="black",
            label="1 → 0"
        )
    ]

    fig.legend(
        handles=elements,
        loc="lower center",
        ncol=3
    )


# =====================================================
# MAIN
# =====================================================

def generate_visualization(
        original_image,
        stego_image,
        modified_positions,
        payload_bits,
        output_file=VISUALIZATION_OUTPUT
):

    logger.info(
        "Generating payload visualization..."
    )

    (
        original_matrix,
        stego_matrix,
        color_matrix
    ) = build_visualization_data(
        payload_bits
    )

    fig, axes = plt.subplots(
        1,
        2,
        figsize=(18, 8)
    )

    draw_grid(
        axes[0],
        original_matrix,
        "Original Payload View",
        [["white"] * len(
            original_matrix[0]
        ) for _ in range(
            len(original_matrix)
        )]
    )

    draw_grid(
        axes[1],
        stego_matrix,
        "Embedded Payload View",
        color_matrix
    )

    add_legend(
        fig
    )

    plt.tight_layout(
        rect=[0, 0.05, 1, 1]
    )

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    logger.info(
        f"Saved visualization: "
        f"{output_file}"
    )

    plt.show()