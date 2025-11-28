compile: clean
	docker build -t irrationals .
run:
	docker run --name extract irrationals $(ARGS)
	docker cp extract:/output.txt ./output.txt
	docker rm -f extract
clean:
	docker rm -f extract
probe: clean
	python probe.py $(ARGS)