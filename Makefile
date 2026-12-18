.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1574 demo
grafico:
	./bin/ara1574 grafico assets/grafico.svg
serve:
	./bin/ara1574 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1574 grafico /tmp/ara1574-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1574-grafico-check.svg
	./bin/ara1574 demo > /dev/null
	./bin/ara1574 plan exemplo/documents.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
