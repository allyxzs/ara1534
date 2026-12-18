.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1534 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1534 demo
grafico:
	./bin/ara1534 grafico assets/grafico.svg
serve:
	./bin/ara1534 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1534 grafico /tmp/ara1534-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1534-grafico-check.svg
	./bin/ara1534 demo > /dev/null
	./bin/ara1534 fines exemplo/multas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
