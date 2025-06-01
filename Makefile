clean-eval: promptfooconfig.yaml .env
	-@promptfoo cache clear
	-@promptfoo eval -j 12 --repeat 3


clean-eval-test: promptfooconfig.yaml .env
	-@promptfoo cache clear
	-@promptfoo eval -j 9

update-promptfoo:
	npm install -g promptfoo@latest