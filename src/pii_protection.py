
import re


def mask_pii(text):
    """
    Detect and mask common personally identifiable information.
    """

    # Mask email addresses
    text = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        '[EMAIL_MASKED]',
        text
    )

    # Mask phone numbers (Sri Lankan and general formats)
    text = re.sub(
        r'(?<!\w)(?:\+94|0)?[ -]?(?:\d[ -]?){9,10}(?!\w)',
        '[PHONE_MASKED]',
        text
    )

    return text


if __name__ == "__main__":

    sample_text = """
    Customer email: ganesha@example.com
    Customer phone: +94771234567
    Product: Retail Item A
    Historical sales: 115
    Predicted sales: 119
    """

    protected_text = mask_pii(sample_text)

    print("ORIGINAL TEXT:")
    print(sample_text)

    print("\nPROTECTED TEXT:")
    print(protected_text)

    assert "ganesha@example.com" not in protected_text
    assert "+94771234567" not in protected_text

    print("\nPII PROTECTION TEST: PASSED")
