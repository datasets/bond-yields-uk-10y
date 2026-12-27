import os

from dataflows import Flow, PackageWrapper, ResourceWrapper, validate
from dataflows import add_metadata, load, set_type, update_resource, dump_to_path


TITLE = "UK 10-year government bond yields since 1984"

# Lead chart. Title and "now" label are filled in from the data by finish().
VIEWS = [
    {
        "name": "yield-since-1984",
        "title": "",
        "resourceName": "quarterly",
        "specType": "plot",
        "spec": {
            "dateFields": ["Date"],
            "height": 400,
            "marginLeft": 48,
            "x": {"label": None},
            "y": {"grid": True, "label": "Yield (%)", "domain": [0, 13]},
            "marks": [
                {"type": "areaY", "x": "Date", "y": "Rate", "y1": 0,
                 "fill": "#111827", "fillOpacity": 0.06, "tip": False},
                {"type": "line", "x": "Date", "y": "Rate", "stroke": "#111827", "tip": True},
                {"type": "text", "staticData": [{"Date": "1990-06-30", "v": 12.1725, "label": "12% in 1990"}],
                 "x": "Date", "y": "v", "text": "label", "fontSize": 11, "textAnchor": "start", "dx": 6, "dy": -4},
                {"type": "text", "staticData": [{"Date": "2020-09-30", "v": 0.2501, "label": "0.25% in 2020"}],
                 "x": "Date", "y": "v", "text": "label", "fontSize": 11, "textAnchor": "end", "dx": -8, "dy": 4},
            ],
        },
    }
]


def say_pct(v):
    """Round a yield the way a person says it: about 4.5%, about 5%."""
    r = round(v * 2) / 2
    return f"about {r:g}%"


def finish(dp_path="datapackage.json", data_path="data/quarterly.csv"):
    """Write the description and chart title from the latest quarter."""
    import csv, json
    rows = list(csv.DictReader(open(data_path)))
    last = rows[-1]
    now = say_pct(float(last["Rate"]))
    year = last["Date"][:4]
    times = round(float(last["Rate"]) / 0.25)
    desc = (
        f"In {year} the UK government paid {times} times as much to borrow for ten years "
        f"as it did in 2020: {now} against 0.25%. In 1990 it paid 12%. The data gives quarterly "
        "and yearly average 10-year yields since 1984, from the Bank of England."
    )
    dp = json.load(open(dp_path))
    out = {}
    for k, v in dp.items():
        if k == "description":
            continue
        out[k] = v
        if k == "title":
            out["description"] = desc
    view = out["views"][0]
    view["title"] = f"UK 10-year borrowing costs fell from 12% to 0.25%, then climbed back to {now}"
    marks = view["spec"]["marks"]
    del marks[4:]  # keep the fixed marks, then add the latest-value label
    marks.append({"type": "text",
                  "staticData": [{"Date": last["Date"], "v": float(last["Rate"]), "label": f"{now[6:]} in {year}"}],
                  "x": "Date", "y": "v", "text": "label", "fontSize": 11, "textAnchor": "end", "dx": -6, "dy": -12})
    json.dump(out, open(dp_path, "w"), indent=2, ensure_ascii=False)
    open(dp_path, "a").write("\n")


def readme(fpath="README.md"):
    if os.path.exists(fpath):
        return open(fpath).read()


bond_uk = Flow(
    add_metadata(
        name="bond-yields-uk-10y",
        title=TITLE,
        sources=[
            {
                "name": "Bank of England",
                "path": "http://www.bankofengland.co.uk/boeapps/iadb/index.asp?Travel=NIxIRx&levels=1&XNotes=Y&C=DUS&G0Xtop.x=51&G0Xtop.y=7&XNotes2=Y&Nodes=X41514X41515X41516X41517X55047X76909X4051X4052X4128X33880X4053X4058&SectionRequired=I&HideNums=-1&ExtraInfo=true#BM",
                "title": "Bank of England",
            }
        ],
        licenses=[
            {
                "name": "OGL-UK-3.0",
                "path": "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
                "title": "Open Government Licence v3.0 (the Bank of England's data)",
            },
            {
                "id": "odc-pddl",
                "path": "http://opendatacommons.org/licenses/pddl/",
                "name": "public_domain_dedication_and_license",
                "title": "Public Domain Dedication and License (the maintainers' own work on the dataset)",
            },
        ],
        views=VIEWS,
        readme=readme(),
    ),
    load(
        load_source="http://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&SeriesCodes=IUQAMNPY&UsingCodes=Y&CSVF=TN&Datefrom=01/Jan/1963",
        skip_rows=[1],
        headers=["Date", "Rate"],
        format="csv",
        name="quarterly",
    ),
    load(
        load_source="http://www.bankofengland.co.uk/boeapps/iadb/fromshowcolumns.asp?csv.x=yes&SeriesCodes=IUAAMNPY&UsingCodes=Y&CSVF=TN&Datefrom=01/Jan/1963",
        skip_rows=[1],
        headers=["Year", "Rate"],
        format="csv",
        name="annual",
    ),
    set_type("Date", resources="quarterly", type="date", format="any"),
    set_type(
        "Rate",
        resources="quarterly",
        type="number",
        description="Quarterly average yield from British Government Securities, 10 year Nominal Par Yield",
    ),
    set_type("Year", resources="annual", type="date", format="any"),
    set_type(
        "Rate",
        resources="annual",
        type="number",
        description="Annual average yield from British Government Securities, 10 year Nominal Par Yield",
    ),
    update_resource(
        "quarterly", **{"path": "data/quarterly.csv", "dpp:streaming": True}
    ),
    update_resource("annual", **{"path": "data/annual.csv", "dpp:streaming": True}),
    validate(),
    dump_to_path(),
)


def flow(parameters, datapackage, resources, stats):
    return bond_uk


if __name__ == "__main__":
    bond_uk.process()
    finish()
