from setuptools import find_packages, setup


setup(
    name="skilgen",
    version="0.1.0",
    description="Generate agent-readable project skills and starter scaffolds from requirements documents.",
    packages=find_packages(include=["skilgen", "skilgen.*"]),
    include_package_data=True,
    python_requires=">=3.9",
    entry_points={"console_scripts": ["skilgen=skilgen.cli.main:main"]},
)
