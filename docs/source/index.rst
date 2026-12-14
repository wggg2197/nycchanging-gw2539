NYC Changing Station Availability
=================================

Overview
--------

This Python package collects and analyzes changing station availability
in public restrooms across the five boroughs of New York City.

It combines NYC Open Data restroom records with population estimates
from the U.S. Census Bureau to compare the availability of changing
stations relative to the population of children under five.

The package also includes a sensitivity analysis to examine how missing
information affects borough-level comparisons.

Installation
------------

This package requires Python 3.13 or higher.

To install the package locally, run the following command from the
project directory.

.. code-block:: bash

   uv sync --no-editable

Quick Start
-----------

The included datasets can be accessed without an API key.

.. code-block:: python

   import nycchanging_gw2539 as nyc

   data = nyc.load_data("availability")
   print(data.head())

To collect new data, request a
`Census API key <https://api.census.gov/data/key_signup.html>`_
and set it as an environment variable.

.. code-block:: python

   import os
   from getpass import getpass

   os.environ["CENSUS_API_KEY"] = getpass("Enter Census API key: ")

The following example reproduces the complete analysis.

.. code-block:: python

   restrooms = nyc.fetch_restrooms()
   acs = nyc.fetch_population()

   operational = nyc.clean_restrooms(restrooms)
   children = nyc.clean_population(acs)

   counts = nyc.summarize_by_borough(operational)
   results = nyc.calculate_availability(counts, children)

   print(results.round(2))

Included Datasets
-----------------

restrooms
~~~~~~~~~

Contains 998 operational public restroom records, including facility
names, locations, accessibility and changing station availability.

population
~~~~~~~~~~

Contains population estimates for children under five in each of
the five NYC boroughs, based on the 2020-2024 ACS 5-Year Estimates.

availability
~~~~~~~~~~~~

Contains borough-level restroom counts, percentages, population
estimates, availability per 1,000 children and sensitivity analysis
results.

Data Sources
------------

- `NYC Open Data <https://data.cityofnewyork.us/d/i7jb-7jku>`_
- `U.S. Census Bureau <https://api.census.gov/data/2024/acs/acs5>`_

API Reference
-------------

Data Collection
~~~~~~~~~~~~~~~

.. autofunction:: nycchanging_gw2539.fetch_restrooms

.. autofunction:: nycchanging_gw2539.fetch_population

Data Cleaning
~~~~~~~~~~~~~

.. autofunction:: nycchanging_gw2539.clean_restrooms

.. autofunction:: nycchanging_gw2539.clean_population

Data Analysis
~~~~~~~~~~~~~

.. autofunction:: nycchanging_gw2539.summarize_by_borough

.. autofunction:: nycchanging_gw2539.calculate_availability

Loading Data
~~~~~~~~~~~~

.. autofunction:: nycchanging_gw2539.load_data