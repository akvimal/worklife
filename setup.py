"""Setup script for building executable."""

from setuptools import setup, find_packages

setup(
    name="WorkHealthManager",
    version="1.0.0",
    author="Your Name",
    description="A desktop app for managing work and maintaining health",
    packages=find_packages(),
    python_requires='>=3.8',
    install_requires=[
        'PyQt5>=5.15.9',
        'plyer>=2.1.0',
        'schedule>=1.2.0',
        'peewee>=3.16.3',
        'darkdetect>=0.8.0',
        'pyqtgraph>=0.13.3',
    ],
    entry_points={
        'console_scripts': [
            'workhealth=src.main:main',
        ],
    },
)
