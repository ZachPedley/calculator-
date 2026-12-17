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
  batch_calculator has been completed by me, README.md, check.sh and Dockerfile have all been changed by me through the coursework
- Feature branch and PR: [coursework, PR Pending]
- Self-review: [Pending step 4]

Final commit before submission = 178b2f0cccbfa133dd16104a4fb4daa04c2dc000

## 2.1. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

First run of test_batch_calculator.py before completing process_calculation()

- Requirement and retained test: [R5&7, test_batch_calculator.py - test_add()]
- Expected result and actual failure: [expected a return of ("OK", 10, ""), actual error = NotImplementedError]
- Before/fix commits: [before - fe4f4c15df89eeec9c45304691ad1043f76c1aff  fix - 972d5c3d13a63c88d1723152c4973df761a50689]
- Failing/passing local runs: [Failing = command - python3 -m pytest -v evidence/local-before.txt 2>&1, outcome - batch_calculator.py:26: NotImplementedError, log path - h-drive/DevOps/calculator/evidence/local-before.txt
                               Passing = command - python3 -m pytest -v evidence/local-after.txt 2>&1 outcome - test_batch_calculator.py::test_add PASSED, log path - h-drive/DevOps/calculator/evidence/local-after.txt]
- Failing/passing CI runs: [Failing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48661255739/job/149562469166#step:5:41, post commit hash - fe4f4c15df89eeec9c45304691ad1043f76c1aff, new saved files in evidence/ - local-before.txt, ci-before.txt, before-commit.txt, ci-before.png, NotImplementedError.png
                            Passing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48678261057/job/149621946311, post commit hash - 972d5c3d13a63c88d1723152c4973df761a50689, new saved files in evidence/ - local-after.txt, fix-commit.txt, ci-after.png]
- CI diagnosis: [Failing = event - push, runner - ubuntu-latest, job - tests, failed step - Run the tests, log message - FAILED test_batch_calculator.py::test_add - NotImplementedError
                 Passing = event - push, runner - ubuntu-latest, job - tests, failed step - N\A, log message - test_batch_calculator.py::test_add PASSED ]
- Cause and implementation fix: [cause - Haven't written the program for batch_calculator.py 
                                fix - written process calculation, tests for the 3 input validations in order and calls the correct function if all the inputs are valid. Can call all 4 functions in calculator.py]
                                
 - Review: [The test exposed missing behavior in the stub and it passed after I implemented the input validation and calls the correct function for the operation that is inputted]

## 2.2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

Fixing a Synatx error after writing test_batch_calculator.py

- Requirement and retained test: [R1-6, test_batch_calculator.py - test_all_incorrect_inputs()]
- Expected result and actual failure: [expected a return - ("ERROR", "", "UNKNOWNOPERATION"), actual error - SyntaxError]
- Before/fix commits: [before - 854f5626786519407b8a6bf8499fb654ebc8bcc7  fix - c1e13037ca2d00426ec3ded842358741b89b591a]
- Failing/passing CI runs: [Failing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48694400016/job/149677728741?pr=11, post commit hash - 983f5668da1facb5d76a8592b356290d07f9ceef, new saved files in evidence/ - SyntaxError.png, mixed-results.csv, summary.txt, results.csv
                            Passing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48696878844/job/149686233760?pr=11, post commit hash - c1e13037ca2d00426ec3ded842358741b89b591a, new saved files in evidence/ - N/A]
- CI diagnosis: [Failing = event - push, runner - ubuntu-latest, job - tests, failed step - Run the tests, log message - ERROR test_batch_calculator.py SyntaxError: expected ':'
                 Passing = event - push, runner - ubuntu-latest, job - tests, failed step - N\A, log message - ]
- Cause and implementation fix: [cause - Accidental use of semicolon instead of colon to declare test_all_incorrect_inputs  
                                fix - Replace the semicolon with a colon]
- Review: [The test exposed a Syntax error within rest_batch_calculator.py that caused the program to crash and not run. After fixing, a new error has been revealed, see 2.3.]

## 2.3. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

Fixing a name errorin test_batch_calculator that stopped the program from running

- Requirement and retained test: [R1-6, test_batch_calculator.py - ]
- Expected result and actual failure: [expected a return - ("ERROR", "", "UNKNOWNOPERATION"), actual error - NameError]
- Before/fix commits: [before - c1e13037ca2d00426ec3ded842358741b89b591a  fix - b063cfe3c0237a08daf77c6fb1cb3cb0c9db849a]
- Failing/passing CI runs: [Failing = URL - https://github.com/ZachPedley/calculator-/actions/runs/48696878844/job/149686233760?pr=11, post commit hash - c1e13037ca2d00426ec3ded842358741b89b591a, new saved files in evidence/ - NameError.png
                            Passing = URL - https://github.com/ZachPedley/calculator-/pull/11/changes/b063cfe3c0237a08daf77c6fb1cb3cb0c9db849a, post commit hash - b063cfe3c0237a08daf77c6fb1cb3cb0c9db849a, new saved files in evidence/ - N/A]
- CI diagnosis: [Failing = event - push, runner - ubuntu-latest, job - tests, failed step - Run the tests, log message - FAILED test_batch_calculator.py::test_all_incorrect_inputs - NameError: name 'process_calcultion' is not defined
                 Passing = event - push, runner - ubuntu-latest, job - tests, failed step - N\A, log message - test_batch_calculator.py::test_all_incorrect_inputs PASSED]
- Cause and implementation fix: [cause - misspelled word, calcultion instead of calculation
                                fix - spell the word correctly]
- Review: [The test has revealed a mistype in an assert that stopped the program from running]

## 2.4. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

Edit Dockerfile and diverge main

- Requirement and retained test: []
- Expected result and actual failure: [expected a return - clean working tree, actual error - Your branch and 'origin/main' have diverged,
and have 1 and 2 different commits each, respectively. ]
- Before/fix commits: [before - fe44c97b3bd88b2e985e8613063c1f4ecc1764fe  fix - 178b2f0cccbfa133dd16104a4fb4daa04c2dc000]
- Failing/passing CI runs: [Failing = URL - N/A, post commit hash - N/A, new saved files in evidence/ - Diverged_branches.png
                            Passing = URL - https://github.com/ZachPedley/calculator-/actions/runs/50047028281, post commit hash - 178b2f0cccbfa133dd16104a4fb4daa04c2dc000, new saved files in evidence/ - Fixed_branches.png]
- CI diagnosis: [N/A]
- Cause and implementation fix: [cause - committing a file from main branch then editing the same file on coursework branch. proceded to push and merge back to main without pushing the commit on main. caused the branches to diverge
                                fix - git reset --hard origin/main <-- updated the local branch to what is stored on github, updating Dockerfile to the new version and fixing the diverged branches]
- Review: [Don't commit on main and not push then change the same file on a different branch, push and merge back to main. this will cause the local main and remote main to diverge
           git fetch --> git log --oneline --decorate --graph --all shows a graph of my branches and commits, helping me understand where I went wrong]

## 3. Repeatable checks and local hook
R8-R9
- Common check script: [local path - Devops/calculator/scripts/check.sh CI - https://github.com/ZachPedley/calculator-/actions/runs/49313633563]
- Prerequisites and hook installation: [README = Commands - prerequisites & Hook setup]
- Blocked commit attempt: [FAILED test_batch_calculator.py::test_subtract - AssertionError: assert ('OK', 5.0, '') == ('OK', 6, '')
                           base commit = 8c36c02823daa79bdc923d9d3ce9a4e5d036e7b9 
                           working-tree state = On branch coursework Your branch is up to date with 'origin/coursework']
- Permitted commit after the fix: [committed an edited README.md after fixing the intentionally broken test, resulting hash = 93f3661dc4a6555ad8bf3aab45a703f254804fd2]
- Hook limitations and independent CI checks: [The pre-commit check can be bypassed by using the command "git commit --no-verify" instead of the regular git commit
                                               CI runs on github and cant be bypassed using a git command]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.
Base commit = 8c36c02823daa79bdc923d9d3ce9a4e5d036e7b9
Commit after fix = 93f3661dc4a6555ad8bf3aab45a703f254804fd2
Changes = changed the expected result in test_batch_calculator.py - test_subtract from 5 to 6, causing the error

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
