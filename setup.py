from setuptools import setup, find_packages

setup(
    name="neurabash",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "openai",
        "requests",
        "colorama",
    ],
    entry_points={
        "console_scripts": [
            "neurabash=neurabash.main:main",
        ],
    },
    author="Muzaffar Khaydarov",
    description="NeuraBash — Where AI meets your terminal.",
    long_description="A developer-focused AI assistant for terminal workflows. Hybrid online/offline LLM integration.",
    long_description_content_type="text/markdown",
    url="https://github.com/mountstorm/neurabash",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)
