import argparse
import sys
import pandas as pd
import re
import urllib.request

def clean_match(text):
    replaced = re.sub(r'<[^>]*>', ' ', text, re.DOTALL) # remove HTML tags
    replaced = re.sub(r'&nbsp;', ' ', replaced)         # replace non-breaking space with a regular space
    replaced = re.sub(r'\s+', ' ', replaced)            # replace multiple spaces with a single space
    return replaced.strip()                             # remove leading and trailing spaces

# regular expressions used to extract specific data from the raw HTML content
REGEXES = {
    "stats": {
        "surrounding_regex": r'<div class="VehicleOverview_containerMoreThanFourItems__691k2">(.*?)<div class="AdTop_adTop__Zm_3_ AdTop_adTopDetail___qbsL">',
        "subregexes": [
            {
                "column": "gearbox",
                "regex": r'Gearbox</div>.*?<div class="VehicleOverview_itemText__AI4dA">(.*?)</div>'
            },
            {
                "column": "power",
                "regex": r'<div class="VehicleOverview_itemTitle__S2_lb">Power</div>.*?<div class="VehicleOverview_itemText__AI4dA">(.*?)</div>'
            },
            {
                "column": "fuel type",
                "regex": r'<div class="VehicleOverview_itemTitle__S2_lb">Fuel type</div>.*?<div class="VehicleOverview_itemText__AI4dA">(.*?)</div>'
            },
            {
                "column": "first registration",
                "regex": r'<div class="VehicleOverview_itemTitle__S2_lb">First registration</div>.*?<div class="VehicleOverview_itemText__AI4dA">(.*?)</div>',
            },
            {
                "column": "mileage",
                "regex": r'<div class="VehicleOverview_itemTitle__S2_lb">Mileage</div>.*?<div class="VehicleOverview_itemText__AI4dA">(.*?)</div>'
            }
        ]
    },
    "others": {
        "subregexes": [
            {
                "column": "model",
                "regex": r'<h1 class="StageTitle_title__ROiR4">(.*?)</h1>',
            },
            {
                "column": "price",
                "regex": r'<span class="PriceInfo_price__XU0aF".*style="--font-size:1.75rem">(.*?).-<sup'
            },
            {
                "column": "color",
                "regex": r'<dt class="DataGrid_defaultDtStyle__soJ6R">Colour</dt>.*?<dd class="DataGrid_defaultDdStyle__3IYpG DataGrid_fontBold__RqU01">(.*?)</dd>'
            },
            {
                "column": "location",
                "regex": r'<a class="scr-link Department_link__xMUEe" href="https://maps.google.com/.*?" target="_blank" rel="noopener noreferrer" data-cs-mask="true">(.*?)</a>'
            }
        ]
    }
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser("Scrape car data from AutoScout24. Pass URLs of offers from https://www.autoscout24.com/ as arguments.")
    # expect URL to be passed as arguments of the script
    parser.add_argument("urls", nargs='+', help="List of URLs to scrape")
    parser.add_argument("--header", action="store_true", help="Print the header of the TSV output") 
    args = parser.parse_args()

    # header of the TSV output
    columns = ["url", "model", "price", "fuel type", "gearbox", "power", "mileage", "first registration", "color", "location"]
    df = pd.DataFrame(columns=columns) # use data frame to store the extracted tabular data

    for url in args.urls:
        try:
            response = urllib.request.urlopen(url)
            html_content = response.read().decode('utf-8') # read the raw HTML content
        except:
            print(f"WARNING: Unable to fetch URL: {url}", file=sys.stderr)
            html_content = "" # set the content to empty string in case of network error
        
        row = {"url": url}
        for dict_entry in REGEXES.values(): # iterate over dictionary entries
            surrounding_content = html_content
            if "surrounding_regex" in dict_entry:
                surrounding_match = re.search(dict_entry["surrounding_regex"], html_content, re.DOTALL)
                if surrounding_match:
                    surrounding_content = surrounding_match.group(0) # get the matched content

            for subregex in dict_entry["subregexes"]:
                match = re.search(subregex["regex"], surrounding_content, re.DOTALL) # search for specific data in the matched content
                if match and len(match.groups()) > 0:
                    row[subregex["column"]] = clean_match(match.group(1))
                else:
                    row[subregex["column"]] = None
                    print(f"WARNING: Unable to extract {subregex['column']} from {url}", file=sys.stderr)
            
        df.loc[len(df)] = row # append the row to the data frame
    
    # print the data frame as TSV
    print(df.to_csv(index=False, sep='\t', header=args.header), end='')
