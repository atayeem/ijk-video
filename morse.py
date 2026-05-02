from manim import *

# ! this function is vibe code
def morse_is_on(morse: str, t: float) -> bool:
    """
    morse: string like "... --- ..." (words separated by spaces)
    t: float in [0.0, 1.0] representing time position in normalized signal duration
    returns: True if light is ON at time t, else False
    """

    DOT = 1.0
    DASH = 3.0
    INTRA_GAP = 1.0
    LETTER_GAP = 3.0
    WORD_GAP = 7.0

    # Build timeline as (start, end, is_on)
    timeline = []
    time = 0.0

    words = morse.strip().split(" ")

    # Normalize total duration first (so we can map t in [0,1])
    total_units = 0.0
    for w_i, word in enumerate(words):
        for l_i, letter in enumerate(word.split("/")):
            for s_i, symbol in enumerate(letter):
                total_units += DOT if symbol == "." else DASH

                # intra-letter gap
                if s_i < len(letter) - 1:
                    total_units += INTRA_GAP

            # letter gap
            if l_i < len(word.split("/")) - 1:
                total_units += LETTER_GAP

        # word gap
        if w_i < len(words) - 1:
            total_units += WORD_GAP

    # Edge case
    if total_units == 0:
        return False

    # Build actual timeline
    for w_i, word in enumerate(words):
        letters = word.split("/")

        for l_i, letter in enumerate(letters):
            for s_i, symbol in enumerate(letter):
                duration = DOT if symbol == "." else DASH
                timeline.append((time, time + duration, True))
                time += duration

                if s_i < len(letter) - 1:
                    timeline.append((time, time + INTRA_GAP, False))
                    time += INTRA_GAP

            if l_i < len(letters) - 1:
                timeline.append((time, time + LETTER_GAP, False))
                time += LETTER_GAP

        if w_i < len(words) - 1:
            timeline.append((time, time + WORD_GAP, False))
            time += WORD_GAP

    # Map t into actual time
    target = t * total_units

    for start, end, is_on in timeline:
        if start <= target < end:
            return is_on

    return False

class MorseCode(Animation):
    def __init__(self, circle: Rectangle, code: str, **kwargs) -> None:
        super().__init__(circle,  **kwargs)
        self.code = code
        self.circle = circle

    def interpolate_mobject(self, alpha: float) -> None:
        if morse_is_on(self.code, alpha):
            self.circle.set_opacity(1)
        else:
            self.circle.set_opacity(0)