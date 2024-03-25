from setuptools import setup, find_packages
import glob

with open('requirements.txt') as file_open:
     requirements = file_open.read().splitlines()

setup(
    name="plasmidCC",
    setup_requires=[
        "setuptools>=38.6.0",
        "setuptools_scm",
        "setuptools_scm_git_archive",
    ],
    use_scm_version={"write_to":"plasmidCC/version.py"},
    #version="1.1.2-beta",
    scripts=[script for script in glob.glob("plasmidCC/scripts/*.py")],
    packages=find_packages(),
    install_requires=requirements,
    include_package_data=True,
    #package_data={'': ['plasmidCC/*']},
    entry_points={
        'console_scripts': [
            'plasmidCC = plasmidCC.plasmid_CC:main',
            #'start = gplas.__main__:start',
            #'dostart = gplas:start'
            ],
    }

)

