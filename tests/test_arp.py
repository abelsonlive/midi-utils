from midi_utils import midi_arp, midi_chord


def test_midi_arp_simple():
    chord = midi_chord("C3", "min")
    notes = list(
        midi_arp(chord, octaves=[1], bpm=60, count=1 / 4, loops=1, style="updown")
    )
    assert len(notes) == 10
    assert notes[0]["length"] == 1000.0
