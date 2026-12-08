
# Purpose - Get any data from a source e.g Kagglehub and download it in custom folder 

from pathlib import Path
import requests
import zipfile
import os
import shutil

def get_data(
    url: str,
    remove_source: bool,
    destination: str,
    zip_file_name: str="data_file.zip"):

  """
  path: link where remote dataset is present e.g link to a Kaggle dataset
  destination: In which folder you want your dataset to be. Root folder will be data and then 'destination.
  remove_source: 'True' if you want to remove the downloaded zip file after extracting data
  zip_file_name: what name you want to give to downloaded file. default is 'data_file.zip'. Give useful name that matches the name of dataset e.g fer2013.zip for FER 2013. If name is not in proper format (doesn't ends with .zip extension, then default name will be used)
  """
  try:
    if not zip_file_name.endswith(".zip"):
      zip_file_name="data_file.zip"

    data_path = Path("data")
    image_path = data_path / destination

    # Make the dataset folder if not present
    if not image_path.is_dir():
      image_path.mkdir(parents=True, exist_ok=True)

    # Download the data zio file if not present already
    if not (image_path / zip_file_name).is_file():
      print(f"Zip file not found, downloading...")
      r = requests.get(url=url, timeout=30)
      r.raise_for_status()

      with open(image_path / zip_file_name, "wb") as f:
        f.write(r.content)

      # extract the zip file data into image_path
      with zipfile.ZipFile(image_path / zip_file_name, "r") as zip_ref:
        zip_ref.extractall(image_path)

    if remove_source:
      # remove the zip file
      os.remove(image_path / zip_file_name)
      print(f"Extracted {image_path / zip_file_name} file to {image_path}")

    return image_path

  except(requests.exceptions.HTTPError,
         requests.exceptions.RequestException,
         zipfile.BadZipFile,
         OSError,
         Exception
         ) as e:
    if isinstance(e, requests.exceptions.HTTPError):
      print(f"HTTP error occured: {e}")
    elif isinstance(e, requests.exceptions.RequestException):
      print(f"Request error occured: {e}")
    elif isinstance(e, zipfile.BadZipFile):
      print(f"Zip extraction error: {e}")
    elif isinstance(e, OSError):
      print(f"File system error: {e}")
    elif isinstance(e, Exception):
      print(f"Unexpected error - Unknown type: {e}")

    if (image_path.exists()):
      print("Cleanning up downloaded files and folders due to errors...")
      shutil.rmtree(path=image_path)

    return None
