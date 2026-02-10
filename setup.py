from setuptools import setup,find_packages
setup(name="nullsec-ghost",version="2.0.0",author="bad-antics",description="Ghost network presence and covert communication framework",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
