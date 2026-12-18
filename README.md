
A Python 3 calculator used from the Terminal, built step by step in SCCM4910 - DevOps.\
No AI has been used for this project

## Acceptance Criteria
1: Calculator must have the 4 basic functions (Add, Subtract, Multiply, Divide)\
2: Must be able to catch incorrect inputs and return the correct message / tuple\
3: Must have CI checks to stop pushing of broken code

## Prerequisits
python3\
pytest 

## Reused material
Given lab material:\
batch_runner.py, batch_calculator.py, math_exam.py, exam.uraz, keep-demo.log

My lab work:\ 
calculator.py, test_calculator.py, README.md, REQUIREMENTS.md, run.sh, check.sh, requirements-dev.txt, Dockerfile

I was given step by step instructions on how to create the files listed in the my lab work section

## Commands
### Activate virtual environment
source /opt/python-venv/sccm-4910/bin/activate

### Basic calculator
nano calculator.py\
python3 calculator.py\
Enter the first number, operator (+ - * /), then second number.

### Batch calculator
nano batch_calculator.py\
python3 batch_calculator.py\
Automatically runs the calculator using values stored in a csv file.

### Check script
mkdir -p scripts\
nano scripts/check.sh\
./check.sh

Extra command to easily run the calculator:\
nano scripts/run.sh\
./run.sh - manually input values and operators into the calculator

### Hook setup
mkdir -p hooks\
nano hooks/pre-commit\
chmod +x hooks/pre-commit\
./hooks/pre-commit

### Docker

