from setuptools import setup, find_packages

setup(
    name="Topsis-Hurreet-102316099",
    version="1.0.0",
    author="Hurreet Kaur",
    description="TOPSIS Implementation",
    packages=find_packages(),
    install_requires=["pandas", "numpy"],
    entry_points={
        'console_scripts': [
            'topsis=topsis.topsis:main',
        ],
    },
)
