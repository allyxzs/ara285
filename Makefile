.PHONY: build test demo grafico serve assets check clean

build:
	python3 -m compileall -q src

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara285 demo

grafico:
	./bin/ara285 grafico assets/grafico.svg

serve:
	./bin/ara285 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara285 demo > /dev/null
	./bin/ara285 acolher exemplo/acolhimento.json > /dev/null
	./bin/ara285 grafico /tmp/grafico-285.svg
	diff assets/grafico.svg /tmp/grafico-285.svg

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
