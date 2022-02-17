from setuptools import setup, find_packages


config = {
    "name": "pytheory",
    "version": "0.0.1",
    "packages": find_packages(),
    "test_requires": [
        'pytest',
    ],
    "author": "Brian Abelson",
    "author_email": "hey@gltd.email",
    "description": "pytheory provides a couple of simple tools to generate midi notes in different scales",
    "url": "https://gitlab.com/gltd",
    "entry_points": {"console_scripts": ["say-gen=saygen:cli"]},
}

setup(**config)
