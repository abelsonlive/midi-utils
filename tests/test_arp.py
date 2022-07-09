from midi_utils import midi_arp, midi_chord
from midi_utils.arp import apply_styles


def test_midi_arp_simple():
    chord = midi_chord("C3", "min")
    notes = list(
        midi_arp(chord, octaves=[1], bpm=60, count=1 / 4, loops=1, styles=["updown"])
    )
    print(notes)
    assert len(notes) == 10
    assert notes[0]["duration"] == 1000.0
    assert False


def test_apply_styles_updown_shift_2():
    notes = [60, 63, 67]
    styled_notes = apply_styles(notes, ["updown", "shift_2"])
    print(styled_notes)
    assert styled_notes == [67, 60, 63]


def test_apply_styles_downup_shift_4():
    notes = [67, 60, 63]
    styled_notes = apply_styles(notes, ["downup", "shift_4"])
    print(styled_notes)
    assert styled_notes == [67, 60, 63]


def test_apply_styles_thumb_up():
    notes = [60, 63, 67, 69, 71]
    styled_notes = apply_styles(notes, ["thumb_up"])
    assert styled_notes == [60, 63, 60, 67, 60, 69, 60, 71]


def test_apply_styles_three_two():
    notes = [60, 63, 67, 69, 71, 69, 71]
    styled_notes = apply_styles(notes, ["three_two"])
    print(styled_notes)
    assert styled_notes == [60, 63, 67, 0, 0, 69, 71]


def test_apply_styles_two_three():
    notes = [60, 63, 67, 69, 71, 67, 69]
    styled_notes = apply_styles(notes, ["two_three"])
    assert styled_notes == [60, 63, 0, 0, 0, 67, 69]


def test_apply_styles_middle_up():
    notes = [60, 63, 67]
    styled_notes = apply_styles(notes, ["middle_up"])
    assert styled_notes == [63, 60, 63, 67]
