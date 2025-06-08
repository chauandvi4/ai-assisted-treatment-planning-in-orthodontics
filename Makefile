clean-eval: promptfooconfig.yaml .env
	-@promptfoo cache clear
	-@promptfoo eval -j 4 --repeat 3

update-promptfoo:
	npm install -g promptfoo@latest