# pytheory 

`pytheory` is a lightweight, pure-python utility for generating scales of midi notes.

## installation 

You can install `pytheory` from PyPI:

```
pip install pytheory
```

## usage

`pytheory` includes a couple of useful function called `midi_scale` for generateing lists of midi notes in particular scales (you can see a full list of provided scales in [`pytheory.constants`](pytheory/constants.py))

```python
from pytheory import midi_scale

midi_scale('C', 'MAJOR', 'C3', 'E5')
# >>> [60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79, 81, 83, 84, 86, 88]
```

It also provides a function for mapping arbitary values to a midi scale. This is useful for generating data sonifications. For instance, you could map an RGB value (which can range from 0-255) to a midi note in a particular scale:

```python
from pytheory import midi_scale, map_to_midi_scale

c_maj_scale = midi_scale('C', 'MINOR', 'C3', 'Eb5')
map_to_midi_scale(155, c_maj_scale, 0, 255)
# >>> 77
```

## tests

A simple test suite is provided which you can run via `pytest`

