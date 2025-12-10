#!/usr/bin/env python

from setuptools import setup, find_packages

with open("README.rst") as f:
    long_description = f.read()

setup(
    name="droopescan",
    version="1.45.2",  # bump so people know it's the fixed one
    description="A plugin-based scanner that aids security researchers in identifying issues with web applications.",
    long_description=long_description,
    author="droope",
    author_email="droope@gmail.com",
    url="https://github.com/droope/droopescan",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "droopescan = droopescan.droopescan:main",
        ],
    },
    install_requires=[
        "cement>=3.0.8",          # Fixed for Python 3.12+
        "pystache",
        "requests>=2.4.0",
        "six",
    ],
    extras_require={
        "test": [
            "nose",
            "coverage",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console",
        "Intended Audience :: Information Technology",
        "Intended Audience :: System Administrators",
        "Intended Audience :: Telecommunications Industry",
        "License :: OSI Approved :: Apache Software License",
        "Natural Language :: English",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Topic :: Security",
        "Topic :: Internet :: WWW/HTTP",
    ],
    python_requires=">=3.9",
)
