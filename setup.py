from setuptools import setup, find_packages

setup(
    name="observability",
    version="0.1",
    packages=find_packages(include=["observability", "observability.*"]),
    install_requires=[
        "requests",  # Example of required dependencies, you can add others
        "python-json-logger",
        "fastapi",  # If you're using FastAPI
        "Django",   # If you're using Django
        "starlette",  # If you're using Starlette with FastAPI
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)

