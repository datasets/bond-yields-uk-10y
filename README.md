<a className="gh-badge" href="https://datahub.io/core/bond-yields-uk-10y"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

In 2026 the UK government paid 20 times as much to borrow for ten years as it did in 2020: about 5% against 0.25%. In 1990 it paid 12%. These are the yields on 10-year government bonds, the standard measure of long-term interest rates.

The data is a direct extract from the Bank of [England IUAAMNPY
series: "Annual average yield from British Government Securities, 10 year
Nominal Par Yield"][boe].

[boe]: http://www.bankofengland.co.uk/boeapps/iadb/index.asp?Travel=NIxIRx&levels=1&XNotes=Y&C=DUS&G0Xtop.x=51&G0Xtop.y=7&XNotes2=Y&Nodes=X41514X41515X41516X41517X55047X76909X4051X4052X4128X33880X4053X4058&SectionRequired=I&HideNums=-1&ExtraInfo=true#BM

## Data

Data from Bank of England (series IUAAMNPY "Annual average yield from British
Government Securities, 10 year Nominal Par Yield") with some minor processing
(see scripts).

Full information about the BoE Yields data may be found on the BoE website at [bankofengland official site](http://www.bankofengland.co.uk/statistics/Pages/iadb/notesiadb/Yields.aspx)

There are several relevant series:

* 10y par yields Annual average - IUAAMNPY - Annual
  * [www.bankofengland.co.uk](http://www.bankofengland.co.uk/boeapps/iadb/index.asp?Travel=NIxIRx&levels=1&XNotes=Y&G0Xtop.x=56&G0Xtop.y=10&C=DUS&XNotes2=Y&Nodes=X41514X41515X41516X41517X55047X76909X4051X4052X4128X33880X4053X4058&SectionRequired=I&HideNums=-1&ExtraInfo=true#BM)
  * 1984-present
  * [Direct download URLs look like](http://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&SeriesCodes=IUMAMNPY&UsingCodes=Y&CSVF=TN&Datefrom=01/Jan/1963&Dateto=01/Jan/2015)
* There are also versions of this series at other granularities down to a day
  * Daily - IUDMNPY - Daily
  * Month average - IUMAMNPY - Monthly
  * End month - IUMMNPY - Monthly
  * Quarterly average - IUQAMNPY - Quarterly
  * End quarter - IUQMNPY - Quarterly
  * Annual average - IUAAMNPY - Annual
  * End year - IUAMNPY - Annual
* 10y par gross redemption yield Annual average - IUAAAJLW - Annual
  * 1984-present (not clear why this ends in 2007)

## Preparation

You will need Python 3.6 or greater and dataflows library to run the script

To update the data run the process script locally:

```
# Install requirements
pip install -r scripts/requirements.txt

# Run the script
python scripts/bond_uk_flow.py
```

## Source and licence

The Bank of England makes this data available under the UK [Open Government Licence][ogl], which allows commercial and non-commercial reuse if you credit the source. Its [terms][tou] say: "Reproduction of data in the Database is subject to the terms of the UK Open Government Licence, allowing and encouraging free and flexible data reuse" (checked 26 December 2026; the Bank's older terms, quoted here until then, did not permit commercial use without its permission).

[tou]: https://www.bankofengland.co.uk/legal
[ogl]: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/

The maintainers put their own work on this dataset under the Public Domain Dedication and License. That covers only material they control: credit the Bank of England when you reuse the figures.
