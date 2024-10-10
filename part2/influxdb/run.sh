#!/bin/bash

# influxdb and influx-cli must be installed and following organization with bucket must exist
ORG_NAME="test-org"
BUCKET_NAME="test-bucket"

curl -s -O https://opendata.ostrava.cz/wp-content/uploads/2021/05/export-statistiky-2020.csv
iconv -f ISO-8859-2 -t UTF-8 export-statistiky-2020.csv > export-statistiky-2020.tmp && mv export-statistiky-2020.tmp export-statistiky-2020.csv

# process the csv file to line protocol format used for InfluxDB import
python3 line_protocol.py -f export-statistiky-2020.csv -o counts.txt

# imports the measurements into InfluxDB, organization test-org, bucket test-bucket must exist
influx write --org $ORG_NAME --bucket $BUCKET_NAME --file counts.txt --precision s

# queries
echo -e "#------------------------- QUERY EXAMPLE - 1 -------------------------#\n"

influx query --org $ORG_NAME "from(bucket: \"${BUCKET_NAME}\")
  |> range(start: 0)
  |> filter(fn: (r) => r._measurement == \"vehicle_count\")
  |> sum()
  |> group()
  |> sort(columns: [\"_value\"], desc: true)
  |> limit(n: 10)
  |> map(fn: (r) => ({location: r.location, fines_count: r._value}))
  |> yield(name: \"Top 10 locations with the highest fines count\")"


echo -e "\n#------------------------- QUERY EXAMPLE - 2 -------------------------#\n"
  
influx query --org $ORG_NAME "import \"date\" 
from(bucket: \"${BUCKET_NAME}\")
  |> range(start: 0)
  |> filter(fn: (r) => r._measurement == \"vehicle_count\" and r.location == \"Rudná x Místecká - směr Vítkovice\")
  |> map(fn: (r) => ({ month: date.month(t: r._time), fines_count: r._value }))
  |> group(columns: [\"month\"], mode: \"by\")
  |> sum(column: \"fines_count\")
  |> group() 
  |> max(column: \"fines_count\")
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
      return { month: month_str, fines_count: r.fines_count }
  })
  |> yield(name: \"The most fined month in Rudná x Místecká - směr Vítkovice\")"
