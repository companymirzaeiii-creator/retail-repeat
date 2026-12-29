from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from zipfile import ZipFile

SOURCE = "tunguz/online-retail"
DIGEST = "b50e8c69f01a0bacc4a7a05dcb38a53afd494fc5dfb0272c4d5d753d67c02d29"


def dataset():
    path = Path(__file__).with_name("data.zip")
    if not path.exists():
        with urlopen("https://api.kaggle.com/v1/datasets/download/" + SOURCE, timeout=90) as response:
            data = response.read()
        if sha256(data).hexdigest() != DIGEST:
            raise ValueError("Kaggle archive changed. Check the dataset version.")
        path.write_bytes(data)
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected local archive")
    return ZipFile(path)
