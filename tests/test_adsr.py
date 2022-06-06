from midi_utils import ADSR
from midi_utils.arp import apply_styles


def test_adsr_iter():
    adsr = ADSR(
        attack=0.2,
        decay=0.2,
        sustain=0.7,
        release=0.3,
        samples=20,
        sig_digits=2,
        is_zero_indexed=True,
    )
    assert list(adsr) == [
        0.25,
        0.5,
        0.75,
        1.0,
        0.93,
        0.85,
        0.78,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.58,
        0.47,
        0.35,
        0.23,
        0.12,
        0.0,
    ]


def test_adsr_next():
    adsr = ADSR(
        attack=0.2,
        decay=0.2,
        sustain=0.7,
        release=0.3,
        samples=20,
        sig_digits=2,
        is_zero_indexed=True,
    )
    assert next(adsr) == 0.25
    assert next(adsr) == 0.5


def test_adsr_release_0():
    adsr = ADSR(
        attack=0.2,
        decay=0.2,
        sustain=0.7,
        release=0.0,
        samples=20,
        sig_digits=2,
        is_zero_indexed=True,
    )
    assert list(adsr) == [0.25, 0.5, 0.75, 1.0, 0.93, 0.85, 0.78, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7]
