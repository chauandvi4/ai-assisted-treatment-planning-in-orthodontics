clean-eval: promptfooconfig.yaml .env
	-@promptfoo cache clear
	-@promptfoo eval -j 2 --repeat 1

update-promptfoo:
	npm install -g promptfoo@latest