import argparse
import pandas as pd
import re
import urllib.request

def remove_html_tags(text):
    return re.sub(r'<[^>]*>', '', text, re.DOTALL)

regexes = {
    "title": {
        "subregexes": [
            {
                "column": "model",
                "regex": r'<h1 class="StageTitle_title__ROiR4">(.*?)</h1>',
            }
        ]
    },
    "price": {
        "subregexes": [
            {
                "column": "price",
                "regex": r'<span class="PriceInfo_price__XU0aF".*style="--font-size:1.75rem">(.*?).-<sup'
            }
        ]
    },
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
    "color": {
        "subregexes": [
            {
                "column": "color",
                "regex": r'<dt class="DataGrid_defaultDtStyle__soJ6R">Colour</dt>.*?<dd class="DataGrid_defaultDdStyle__3IYpG DataGrid_fontBold__RqU01">(.*?)</dd>'
            }
        ]
    }
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("urls", nargs='+', help="List of URLs to scrape")
    args = parser.parse_args()

    columns = ["url", "model", "price", "fuel type", "gearbox", "power", "mileage", "first registration", "color"]
    df = pd.DataFrame(columns=columns)

    for url in args.urls:
        response = urllib.request.urlopen(url)
        html_content = response.read().decode('utf-8')
        
        row = {"url": url}
        for value in regexes.values():
            if "surrounding_regex" in value:
                surrounding_match = re.search(value["surrounding_regex"], html_content, re.DOTALL)
                if surrounding_match:
                    surrounding_match = surrounding_match.group(0)
                else:
                    row = {column: None for column in columns}
                    row["url"] = url
                    continue
            else:
                surrounding_match = html_content

            for subregex in value["subregexes"]:
                match = re.search(subregex["regex"], surrounding_match, re.DOTALL)
                if match:
                    row[subregex["column"]] = remove_html_tags(match.group(1))
                else:
                    row[subregex["column"]] = None
            
        df.loc[len(df)] = row

    print(df.to_csv(index=False, sep='\t', header=False), end='')
