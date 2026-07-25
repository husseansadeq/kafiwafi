# setup.py
# Al-Kafi Al-Wafi — Package Setup

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="al-kafi-al-wafi",
    version="1.0.0",
    author="NMAS Team",
    author_email="contact@nmas-medical.org",
    description="AI-powered medical education system for Internal Medicine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/al-kafi-al-wafi",
    packages=find_packages(exclude=["tests", "docs", "deploy"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Intended Audience :: Healthcare Industry",
        "Topic :: Education :: Computer Aided Instruction (CAI)",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Natural Language :: Arabic",
        "Natural Language :: English",
    ],
    python_requires=">=3.10",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "mypy>=1.5.0",
            "flake8>=6.1.0",
            "black>=23.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "al-kafi=app:main",
        ],
    },
    include_package_data=True,
    package_data={
        "locales": ["ar/*", "en/*"],
        "docs": ["*.md"],
    },
)
