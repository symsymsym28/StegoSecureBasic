"""
main.py

Secure Steganography System

Features:
1. Hide Secret Message
2. Extract Secret Message
3. Exit
"""

import os

from image_utils import (
    load_image,
    save_image,
    print_image_stats
)

from embed import (
    embed_message
)

from extract import (
    extract_message
)

from visualize import (
    generate_visualization
)

from config import (
    STEGO_IMAGE_NAME
)

from logger import (
    logger
)

from exceptions import (
    StegoException
)


# =====================================================
# BANNER
# =====================================================

def print_banner():

    print("\n" + "=" * 60)

    print("SECURE IMAGE STEGANOGRAPHY SYSTEM")

    print("=" * 60)

    print(
        "AES-GCM Encryption | "
        "Password-Based Embedding | "
        "LSB Matching"
    )

    print("=" * 60)


# =====================================================
# MENU
# =====================================================

def display_menu():

    print("\nChoose an option:")

    print("1. Hide Secret Message")

    print("2. Extract Secret Message")

    print("3. Exit")


# =====================================================
# EMBEDDING WORKFLOW
# =====================================================

def hide_message_workflow():

    print("\n[ EMBEDDING MODE ]")

    image_path = input(
        "\nEnter image path: "
    ).strip()

    if not os.path.exists(
            image_path
    ):

        print(
            "\nImage not found."
        )

        return

    password = input(
        "Enter password: "
    )

    secret_message = input(
        "Enter secret message: "
    )

    original_image = load_image(
        image_path
    )

    print_image_stats(
        original_image
    )

    (
    stego_image,
    modified_positions,
    embedded_bits,
    payload_bits
    ) = embed_message(
        original_image,
        secret_message,
        password
    )

    output_path = (
        STEGO_IMAGE_NAME
    )

    save_image(
        stego_image,
        output_path
    )

    print(
        f"\nStego image saved as:"
    )

    print(
        f"{output_path}"
    )

    print(
        f"\nEmbedded Bits: "
        f"{embedded_bits}"
    )

    logger.info(
        "Stego image saved."
    )

    choice = input(
        "\nGenerate visualization? (y/n): "
    ).lower()

    if choice == "y":

        generate_visualization(
            original_image,
            stego_image,
            modified_positions,
            payload_bits
        )

        print(
            "\nVisualization generated."
        )


# =====================================================
# EXTRACTION WORKFLOW
# =====================================================

def extract_message_workflow():

    print("\n[ EXTRACTION MODE ]")

    image_path = input(
        "\nEnter stego image path: "
    ).strip()

    if not os.path.exists(
            image_path
    ):

        print(
            "\nImage not found."
        )

        return

    password = input(
        "Enter password: "
    )

    image_array = load_image(
        image_path
    )

    recovered_message = (
        extract_message(
            image_array,
            password
        )
    )

    print("\n" + "=" * 60)

    print(
        "RECOVERED MESSAGE"
    )

    print("=" * 60)

    print(
        recovered_message
    )

    print("=" * 60)


# =====================================================
# MAIN LOOP
# =====================================================

def main():

    print_banner()

    while True:

        try:

            display_menu()

            choice = input(
                "\nEnter choice: "
            ).strip()

            if choice == "1":

                hide_message_workflow()

            elif choice == "2":

                extract_message_workflow()

            elif choice == "3":

                print(
                    "\nExiting..."
                )

                logger.info(
                    "Application terminated."
                )

                break

            else:

                print(
                    "\nInvalid choice."
                )

        except StegoException as e:

            logger.error(
                str(e)
            )

            print(
                f"\nError: {e}"
            )

        except KeyboardInterrupt:

            print(
                "\n\nProgram interrupted."
            )

            break

        except Exception as e:

            logger.exception(
                "Unexpected error"
            )

            print(
                f"\nUnexpected Error: {e}"
            )


# =====================================================
# ENTRY POINT
# =====================================================

if __name__ == "__main__":

    main()