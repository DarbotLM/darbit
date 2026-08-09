# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Character sets for the native darbit OCR text recognizer.

English-first character sets for CTC-based sequence recognition. Index 0 is always reserved for the CTC "blank" token;
callers should not include a blank symbol in their own charset strings.
"""

from __future__ import annotations

import string

# Digits + English upper/lower case letters, the most common recognition target for English-first OCR.
ENGLISH_ALNUM: str = string.digits + string.ascii_uppercase + string.ascii_lowercase

# ENGLISH_ALNUM plus common punctuation seen in scanned English documents and UI text.
ENGLISH_PRINTABLE: str = ENGLISH_ALNUM + " .,:;'\"!?-_/\\()[]{}#&@%+=*<>"

DEFAULT_CHARSET: str = ENGLISH_PRINTABLE

CTC_BLANK: str = "<blank>"


class CTCLabelConverter:
    """Bidirectional mapping between characters and CTC class indices, plus a greedy CTC decoder.

    Attributes:
        charset (str): Ordered string of recognizable characters (excluding the blank token).
        blank_idx (int): Class index reserved for the CTC blank token, always ``0``.
        char2idx (dict[str, int]): Mapping from character to class index (1-based, 0 is blank).
        idx2char (dict[int, str]): Mapping from class index back to character.

    Examples:
        >>> converter = CTCLabelConverter("ab")
        >>> converter.num_classes
        3
        >>> converter.encode(["ab", "ba"])
        ([1, 2, 2, 1], [2, 2])
        >>> converter.decode_greedy([[1, 1, 0, 2]])
        ['ab']
    """

    def __init__(self, charset: str = DEFAULT_CHARSET) -> None:
        """Initialize the converter with a fixed character set.

        Args:
            charset (str): Ordered, duplicate-free string of characters the model can predict.
        """
        if not charset:
            raise ValueError("charset must be a non-empty string")
        if len(set(charset)) != len(charset):
            raise ValueError("charset must not contain duplicate characters")
        self.charset = charset
        self.blank_idx = 0
        self.char2idx = {c: i + 1 for i, c in enumerate(charset)}
        self.idx2char = {i + 1: c for i, c in enumerate(charset)}

    @property
    def num_classes(self) -> int:
        """Return the total number of output classes, including the reserved blank class."""
        return len(self.charset) + 1

    def encode(self, texts: list[str]) -> tuple[list[int], list[int]]:
        """Encode a batch of strings into a flat list of class indices plus per-sample lengths.

        Args:
            texts (list[str]): Ground-truth strings to encode; unsupported characters are dropped.

        Returns:
            (tuple[list[int], list[int]]): Flat concatenated indices (for `torch.nn.CTCLoss`) and per-sample lengths.
        """
        lengths = []
        flat: list[int] = []
        for text in texts:
            idxs = [self.char2idx[c] for c in text if c in self.char2idx]
            flat.extend(idxs)
            lengths.append(len(idxs))
        return flat, lengths

    def decode_greedy(self, class_indices: list[list[int]]) -> list[str]:
        """Greedily decode per-timestep argmax class indices into text using standard CTC collapsing.

        Consecutive duplicate predictions are merged and blank tokens are removed, per the standard CTC decoding rule.

        Args:
            class_indices (list[list[int]]): Per-sample sequence of argmax class indices, one list per sample.

        Returns:
            (list[str]): Decoded text for each sample.
        """
        results = []
        for seq in class_indices:
            chars = []
            prev = None
            for idx in seq:
                if idx != self.blank_idx and idx != prev:
                    chars.append(self.idx2char.get(idx, ""))
                prev = idx
            results.append("".join(chars))
        return results
