from importlib.resources import files
import pandas as pd


def load_data(name):
    """Load a dataset included in the package.

    Parameters
    ----------
    name : str
        Dataset name: "restrooms", "population" or "availability".

    Returns
    -------
    pandas.DataFrame
        The requested dataset.

    Raises
    ------
    ValueError
        If the dataset name is invalid.

    Examples
    --------
    >>> from nycchanging_gw2539 import load_data
    >>> data = load_data("population")
    >>> data.shape
    (5, 2)
    """
    datasets = ["restrooms", "population", "availability"]

    if name not in datasets:
        raise ValueError("Choose restrooms, population or availability.")

    data_dir = files("nycchanging_gw2539") / "data"
    file = data_dir / f"{name}.csv"

    with file.open("rb") as f:
        return pd.read_csv(f)