# CKM Change Requests Downloader
This script downloads change request data from a selected openEHR Clinical Knowledge Manager (CKM) REST API endpoint, flattens the JSON structure, and exports the results to an Excel file.
## Features
- Downloads change requests in paginated chunks from a CKM instance (tested with CKM version ≥ 1.21.0).
- Flattens nested JSON fields (including `ckmResource`) into a tabular format using pandas.
- Exports the data to an Excel file (`change_requests.xlsx`).
## Requirements
- Python 3.7+
- [pandas](https://pandas.pydata.org/)
- [requests](https://docs.python-requests.org/)
Install dependencies with:
```bash
pip install pandas requests
```

## Usage
1. **Edit the script** to select the CKM instance you want to query by setting the baseurl variable. Available URLs are listed in the script.

2. **Run the script**:
```bash
python get_change_requests_V2.py
```
The script will download all change requests (in chunks of 100 by default) and save them to change_requests.xlsx in the current directory.

## Configuration
- To change the CKM instance, modify the baseurl variable in the script.
- To adjust the chunk size or maximum number of chunks, modify the parameters in the get_JSON_from_CKM_size function call.

## License
Apache 2.0 License
Copyright 2025, CatSalut. Servei Català de la Salut
Author: Martin A. Koch, PhD

## Disclaimer
This script is provided as is, without warranty of any kind. The author and CatSalut accept no responsibility for any damage, loss of data, or other issues arising from the use of this script. Use at your own risk.




You can copy and paste this directly into your `README.md` file. Let me know if you need an