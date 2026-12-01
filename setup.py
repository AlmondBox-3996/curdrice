from setuptools import setup

with open("README.md", encoding="utf-8") as r:
    Long_desc = r.read()

setup(
    name = 'curdrice-v2',
    version = '0.1.1',
    description = 'A CLI tool for automating machine learning classification and regression workflows',
    long_description_content_type = "text/markdown",
    long_description = Long_desc,
    url = 'https://github.com/AlmondBox-3996/curdrice',
    project_urls = {
        'Source': 'https://github.com/AlmondBox-3996/curdrice',
        'Bug Tracker': 'https://github.com/AlmondBox-3996/curdrice/issues',
    },
    keywords = ['machine-learning', 'automl', 'cli', 'scikit-learn', 'classification', 'regression'],
    packages = ['curdrice'],
    include_package_data = True,
    install_requires = ['click','numpy','pandas', 'scikit-learn', 'openpyxl', 'scikit-learn-extra', 'mlxtend', 'joblib', 'tabulate'],
    classifiers = [
            'Programming Language :: Python :: 3',
            'Operating System :: OS Independent',
            'License :: OSI Approved :: MIT License'
            ],
    license = 'MIT',
    entry_points = '''
    [console_scripts]
    curdrice = curdrice.main:curdrice
    '''
)