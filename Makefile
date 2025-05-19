clean-eval: promptfooconfig.yaml
	@echo 1. step: Clearing promptfoo cache
	@promptfoo cache clear
	@echo.
	@echo 2. step: Running tests...
	-@promptfoo eval -j 9 --repeat 3
	@echo.
	@echo Tests done.
	@echo Test results can be viewed at: http://localhost:15500
