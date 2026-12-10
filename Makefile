# His Majesty's Programming Language: run and test commands.
# Run these from the GroupWritten folder.

PYTHON = python3
MAIN = new_SRC/main.py

# Program run by "make run"; override with: make run FILE=new_SRC/test_files/fact.mj
FILE = new_SRC/test_files/helloWorld.mj

DEMOS = new_SRC/test_files/helloWorld.mj new_SRC/test_files/odd_or_even.mj \
        new_SRC/test_files/fact.mj new_SRC/test_files/max_char.mj \
        new_SRC/test_files/fascinating.mj

.PHONY: run demos test clean docs clean-docs

# Run one program.
run:
	$(PYTHON) $(MAIN) $(FILE)

# Run the five demo programs.
demos:
	@for f in $(DEMOS); do echo "== $$f"; $(PYTHON) $(MAIN) $$f; done

# Run every tests/*.mj and compare its output (stdout and stderr) with
# the matching .expected file.
test:
	@pass=0; fail=0; \
	for f in tests/*.mj; do \
	  exp=$${f%.mj}.expected; \
	  if $(PYTHON) $(MAIN) $$f 2>&1 | diff -q - $$exp > /dev/null; then \
	    pass=$$((pass+1)); \
	  else \
	    fail=$$((fail+1)); echo "FAIL: $$f"; \
	    $(PYTHON) $(MAIN) $$f 2>&1 | diff - $$exp; \
	  fi; \
	done; \
	echo "$$pass passed, $$fail failed"; \
	[ $$fail -eq 0 ]

# Delete Python's cached bytecode folders.
clean:
	$(PYTHON) -c "import pathlib, shutil; [shutil.rmtree(p) for p in pathlib.Path('.').rglob('__pycache__')]"
# Generate Doxygen
docs:
	doxygen Doxyfile
#cleanup Doxygen files
clean-docs:
	rm -rf docs/html docs/latex