#!/bin/bash

# IMPORTANT: run `export TOKEN=<your_token>` before launching this script

# influxdb and influx-cli must be installed and following organization with bucket must exist (or will be created)
ORG_NAME="test-org"
BUCKET_NAME="test-bucket"

curl -s -O https://opendata.ostrava.cz/wp-content/uploads/2021/05/export-statistiky-2020.csv
iconv -f ISO-8859-2 -t UTF-8 export-statistiky-2020.csv > export-statistiky-2020.tmp && mv export-statistiky-2020.tmp export-statistiky-2020.csv

# process the csv file to line protocol format used for InfluxDB import
python3 line_protocol.py -f export-statistiky-2020.csv -o counts.txt

# storage definition and data import
influx org create --name $ORG_NAME --token=$TOKEN                       # create organization
influx bucket create --name $BUCKET_NAME --org $ORG_NAME --token=$TOKEN # create bucket within the previously created organization
influx write --org $ORG_NAME --bucket $BUCKET_NAME --file counts.txt --precision s --token=$TOKEN   # import data

# queries
echo -e "#------------------------- QUERY EXAMPLE - 1 -------------------------#\n"

influx query --token=$TOKEN --org $ORG_NAME "from(bucket: \"${BUCKET_NAME}\")
  |> range(start: 0)
  |> filter(fn: (r) => r._measurement == \"vehicle_count\")
  |> sum()
  |> group()
  |> sort(columns: [\"_value\"], desc: true)
  |> limit(n: 10)
  |> map(fn: (r) => ({crossings: r._value, intersection: r.location}))
  |> yield(name: \"10 intersections with the heaviest traffic\")"


echo -e "\n#------------------------- QUERY EXAMPLE - 2 -------------------------#\n"
  
influx query --org $ORG_NAME --token=$TOKEN "import \"date\" 
from(bucket: \"${BUCKET_NAME}\")
  |> range(start: 0)
  |> filter(fn: (r) => r._measurement == \"vehicle_count\" and r.location == \"Rudná x Místecká - směr Vítkovice\")
  |> map(fn: (r) => ({ month: date.month(t: r._time), crossings: r._value }))
  |> group(columns: [\"month\"], mode: \"by\")
  |> sum(column: \"crossings\")
  |> group() 
  |> max(column: \"crossings\")
  |> map(fn: (r) => {
      month_str = if r.month == 1 then \"January\" 
                  else if r.month == 2 then \"February\" 
                  else if r.month == 3 then \"March\" 
                  else if r.month == 4 then \"April\" 
                  else if r.month == 5 then \"May\" 
                  else if r.month == 6 then \"June\" 
                  else if r.month == 7 then \"July\" 
                  else if r.month == 8 then \"August\" 
                  else if r.month == 9 then \"September\" 
                  else if r.month == 10 then \"October\" 
                  else if r.month == 11 then \"November\" 
                  else \"December\"
      return { crossings: r.crossings, month: month_str }
  })
  |> yield(name: \"Month with the heaviest traffic in Rudná x Místecká - směr Vítkovice\")"
