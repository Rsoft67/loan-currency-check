"""Official euro rates of the European Central Bank -> rates.csv."""
import io
import urllib.request
import zipfile

URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
data = urllib.request.urlopen(URL, timeout=60).read()
open("rates.csv", "wb").write(zipfile.ZipFile(io.BytesIO(data)).read("eurofxref-hist.csv"))
