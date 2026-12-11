# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [7a7d226dba7423d568de51f5dad603726cf34fa9]
- Reused lab files, tests and examples: [batch_runner.py, batch_calculator.py, math_exam.py, exam.uraz, keep-demo.log <- source = given lab material]
  [calculator.py, test_calculator.py, README.md, REQUIREMENTS.md, run.sh, check.sh, requirements-dev.txt, Dockerfile <- source = My work in labs, told what to do]
- Feature branch and PR: [coursework, PR Pending]
- Self-review: [Pending step 4]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R 7, test_batch_calculator.py - test_add()]
- Expected result and actual failure: [expected a return of ("OK", 10, ""), actual error = NotImplementedError]
- Before/fix commits: [before - fe4f4c15df89eeec9c45304691ad1043f76c1aff  fix - 972d5c3d13a63c88d1723152c4973df761a50689]
- Failing/passing local runs: [Failing = command - python3 -m pytest -v evidence/local-before.txt 2>&1, outcome - batch_calculator.py:26: NotImplementedError, log path - h-drive/DevOps/calculator/evidence/local-before.txt
                               Passing = command - python3 -m pytest -v evidence/local-after.txt 2>&1 outcome - test_batch_calculator.py::test_add PASSED, log path - h-drive/DevOps/calculator/evidence/local-after.txt]
- Failing/passing CI runs: [Failing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48661255739/job/149562469166#step:5:41, post commit hash - fe4f4c15df89eeec9c45304691ad1043f76c1aff, saved files in evidence/ - local-before.txt, ci-before.txt, before-commit.txt, ci-before.png, NotImplementedError.png
                            Passing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48678261057/job/149621946311, post commit hash - 972d5c3d13a63c88d1723152c4973df761a50689, new saved files in evidence/ - local-after.txt, fix-commit.txt, ci-after.png]
- CI diagnosis: [Failing = event - push, runner - ubuntu-latest, job - tests, failed step - Run the tests, log message - FAILED test_batch_calculator.py::test_add - NotImplementedError
                 Passing = event - push, runner - ubuntu-latest, job - tests, failed step - N\A, log message - test_batch_calculator.py::test_add PASSED ]
- Cause and implementation fix: [cause - Haven't written the program for batch_calculator.py 
                                fix - written process calculation, tests for the 3 input validations in order and calls the correct function if all the inputs are valid. Can call all 4 functions in calculator.py]
                                
 - Review: [The test exposed missing behavior in the stub and it passed after I implemented the input validation and calls the correct function for the operation that is inputted]

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [Normal = commands - python3 batch_runner.py data/normal.csv results.csv, output/diagnostic paths - caclulator/evidence/results.csv
                             Mixed = commands - python3 batch_runner.py data/mixed.csv mixed-results.csv > evidence/summary.txt 2> evidence/errors.txt, output/diagnostic paths - calculator/evidence/errors.txt & summary.txt]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
