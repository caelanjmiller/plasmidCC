from setuptools import setup, find_packages

with open('requirements.txt') as file_open:
     requirements = file_open.read().splitlines()

setup(
    name="plasmidECQ",
    setup_requires=[
        "setuptools>=38.6.0",
        "setuptools_scm",
        "setuptools_scm_git_archive",
    ],
    use_scm_version={"write_to":"plasmidCC/version.py"},
    #version="1.1.2-beta",
    #scripts=["gplas/snakefiles/mlplasmidssnake.smk"],
    packages=find_packages(),
    install_requires=requirements,
    include_package_data=True,
    package_data={'': ['plasmidCC/*']},
    entry_points={
        'console_scripts': [
            'plasmidECQ = plasmidCC.plasmidEC:main',
            #'start = gplas.__main__:start',
            #'dostart = gplas:start'
            ],
    }

)

