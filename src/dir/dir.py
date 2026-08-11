#!/bin/python3
import requests, argparse
import requests.exceptions as reex

parser = argparse.ArgumentParser(description="Directory enumeration.")
parser.add_argument(
    "-f", "--file", help="The file containing key words.", required=True
)
parser.add_argument(
    "-u",
    "--url",
    help="The url to attack. Make sure to include the scheme.",
    required=True,
)
parser.add_argument("-t", "--timeout", help="Timeout for a request.", required=False)
args = parser.parse_args()

url = args.url.rstrip("/")

codes = [200, 204, 301, 302, 307, 308, 401, 403]
paths_tried = 0
try:
    timeout = int(args.timeout)
    with open(args.file, "r") as file:
        print("Paths Found:")
        for word in file:
            word = word.strip()
            if not word:
                continue
            try:
                res = requests.get(f"{url}/{word}", timeout=timeout)
                paths_tried += 1
                if res.status_code in codes:
                    print(
                        f"[Status Code: {res.status_code}, Length {len(res.text)}] Path: {word}"
                    )
            except reex.ConnectionError as c_err:
                print(f"Name resolution or connection error for {url}: {c_err}")
            except reex.Timeout:
                print(f"Request timed out for: {url}/{word}")
            except reex.RequestException as req_err:
                print(f"Request error for {url}/{word}: {req_err}")
except ValueError as v_err:
    print(f"Invalid value provided: {v_err}")
except FileNotFoundError as f_err:
    print(f"Invalid file path provided: {f_err.filename}")

print("Total paths tried:", paths_tried)