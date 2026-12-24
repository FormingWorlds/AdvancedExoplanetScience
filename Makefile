.PHONY: install html clean

install:
	pip install -r requirements.txt
	pip install --no-deps .

html:
	jupyter-book build book/ -W --keep-going

clean:
	jupyter-book clean book/
