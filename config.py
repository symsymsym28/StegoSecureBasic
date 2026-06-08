# Configuration values
"""
Configuration Settings
"""

# ==========================
# Cryptography
# ==========================

PBKDF2_ITERATIONS = 300000

KEY_LENGTH = 32

AES_NONCE_LENGTH = 12

SALT_LENGTH = 16

# ==========================
# Payload Metadata
# ==========================

HEADER_LENGTH_BYTES = 4

# ==========================
# Visualization
# ==========================

GRID_SIZE = 20

VISUALIZATION_OUTPUT = "visualization.png"

# ==========================
# Supported Formats
# ==========================

SUPPORTED_FORMATS = [
    ".png",
    ".bmp"
]

# ==========================
# Output Files
# ==========================

STEGO_IMAGE_NAME = "stego_output.png"

LOG_FILE = "secure_stego.log"