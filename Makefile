clean-eval: promptfooconfig.yaml .env
	-@promptfoo cache clear
	-@promptfoo eval -j 9 --repeat 3


clean-eval-test: promptfooconfig.yaml .env
	-@promptfoo cache clear
	-@promptfoo eval -j 9
