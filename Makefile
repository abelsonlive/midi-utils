
clean:
	find . | grep -E "(__pycache__|\.pyc|\.pyo|\.egg-info)" | xargs rm -rf
	rm -rf build/ dist/

test:
	pytest -vv

lint:
	black midi_utils/*.py tests/*.py *.py

build: clean
	pip install -e .

pypi: clean
	python setup.py sdist
	twine upload dist/*
	
