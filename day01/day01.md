# Agentic AI

## Prerequisites
* Generative AI
* Python
    - Language Syntax: variables, control structures
    - Functions
    - Collections: list, tuple, dictionary
    - Python modules **
    - Python virtual envioronment **
    - Environment variables **
* Python Libraries
    - Pandas
    - requests **

## Python Modules
* Module: Reusable python files containing python code (functions, variables, classes, ...)
* One .py file = One python module
* Advantages
    - Reusability - Avoid code duplication
    - Better code organization
    - Better code collaboration
* Built-in modules e.g. os, math, random, datetime, ...

## __name__ variable
* When a module is executed with python command, the __name__ built-in python variable consider the running module name as "__main__" by default.
    > python app.py
    - here app.py module name is taken as "__main__".
* When a module is imported, the __name__ consider the name of module as its file name (without extension)
    > import geometry
    - here geometry.py module name is taken as "geometry".

## Package
- Package = Folder that contains reusable python modules.

## Third-party Python modules/packages
- No available in basic python installation.
- Many of these modules are hosted on PyPI = Python Package Index
- These module can be installed on our computer using pip.
- "pip" is python package manager - used to download & install python packages.
    - pip --> pip installs packages (recursive acronym)
- Installation command
    > pip install package-name
        - installs latest package
    > pip install package-name==version
        - installs package with specific version number
- Other pip commands
    > pip list
        - show installed packages
    > pip show package-name
        - show installed package info/location
    > pip uninstall package-name
        - uninstalls python package

## Virtual Python Environment
* Different applications may need different python package versions.
    - e.g. Project A - requests package 2.20.0
    - e.g. Project B - requests package 2.28.1
* Global package installation can cause version conflict errors.
* Solution: Create separate isolate execution envioronment for each application - called as virtual envioronment.
* venv contains:
    - python interpreter
    - built-in packages
    - site-packages directory - for external packages (pip install)
* Python3.3+ has built-in virtual envioronment support.



