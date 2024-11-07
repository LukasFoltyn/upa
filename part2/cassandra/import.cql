-- delete the keyspace if it already exists
DROP KEYSPACE IF EXISTS pocitova_mapa;

-- create new keyspace (database instance)
CREATE KEYSPACE IF NOT EXISTS pocitova_mapa
WITH replication = { 'class': 'SimpleStrategy', 'replication_factor': '1' };

-- print out some information about the created keyspace
DESCRIBE KEYSPACE pocitova_mapa;

-- activate the keyspace
USE pocitova_mapa;

-- create a new table for storing the records
CREATE TABLE IF NOT EXISTS feelings (
  NAZOR text,
  DATUM date,
  OBVOD text,
  X_WGS84 double,
  Y_WGS84 double,
  POHLAVI text,
  ZIJU text,
  VOLNY_CAS text,
  VEK text,
  KOMENTAR text,
  ID UUID,
  PRIMARY KEY (
    (OBVOD),
    DATUM,
    ID -- necessary for the uniqueness of the records, otherwise the records would be overwritten
  )
)
WITH comment = 'The feelings of Ostrava residents and visitors regarding the different parts of the city.';

-- print out some information about the created table
DESCRIBE feelings;

-- import the data from the CSV file
COPY feelings (
  ID,
  NAZOR,
  DATUM,
  OBVOD,
  X_WGS84,
  Y_WGS84,
  POHLAVI,
  ZIJU,
  VOLNY_CAS,
  VEK,
  KOMENTAR
)
FROM 'pocitova_mapa.csv'
WITH HEADER = true;

-- create an index on the age column so we can use it in the queries
CREATE INDEX age ON feelings (VEK);
