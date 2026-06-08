"""
Custom Exceptions
"""


class StegoException(Exception):
    """
    Base Steganography Exception
    """
    pass


class UnsupportedImageFormatError(
    StegoException
):
    pass


class ImageCapacityError(
    StegoException
):
    pass


class AuthenticationError(
    StegoException
):
    pass


class CorruptedImageError(
    StegoException
):
    pass


class PayloadExtractionError(
    StegoException
):
    pass