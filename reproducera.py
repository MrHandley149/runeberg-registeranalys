#!/usr/bin/env python3
"""Runeberg 1950–1965, reproducible machine-only screen (stdlib only).
No network writes, no external messages, no editing of source files.
"""
import argparse, csv, hashlib, json, re, unicodedata
from collections import Counter
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode

A_URL = "https://runeberg.org/authors/a.lst"
Q_URL = "https://qlever.cs.uni-freiburg.de/api/wikidata"
EXPECTED_SHA = "bdcb2276ff2f4f29df8337e3f19fdb18b92eb5ddb8c0059548771630d4a130be"
QUERY = """PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT DISTINCT ?person ?name ?b ?d ?occupation WHERE {
 VALUES ?country {wd:Q34 wd:Q20 wd:Q35 wd:Q33 wd:Q189}
 VALUES ?occupation {wd:Q36180 wd:Q49757 wd:Q333634 wd:Q6625963 wd:Q214917}
 ?person wdt:P27 ?country; wdt:P106 ?occupation;
 wdt:P570 ?d; rdfs:label ?name.
 FILTER(LANG(?name) = "en")
 FILTER(YEAR(?d) >= 1950 && YEAR(?d) <= 1965)
 OPTIONAL {?person wdt:P569 ?b}
}"""
# Fixed focus years are the four low Runeberg years in the original question.
FOCUS = {1952, 1955, 1958, 1962}
CATEGORIES = ("rätt år", "fel/saknat år", "ingen match")

def norm(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value).casefold().replace("ø", "o").replace("æ", "ae") if c.isalnum())

def tok(value):
    return {norm(x) for x in re.findall(r"[^\W_]+", value, re.UNICODE) if len(norm(x)) >= 2}

def download(url, accept=None):
    headers = {"User-Agent": "NordicAuthorRegisterAudit/1.0"}
    if accept:
        headers["Accept"] = accept
    with urlopen(Request(url, headers=headers), timeout=90) as response:
        return response.read()

def parse_register(raw):
    lines = raw.decode("latin1").splitlines()
    rows = [line.split("|") for line in lines if line and not line.startswith("#")]
    if not rows or any(len(row) != 7 for row in rows):
        raise ValueError("Unexpected a.lst structure; inspect and adapt before proceeding")
    return rows

def machine_match(people_data, rows):
    people = {}
    for x in people_data:
        qid = x["person"]["value"].split("/")[-1]
        name = x["name"]["value"]
        birth = x.get("b", {}).get("value", "")[:4]
        death = x["d"]["value"][:4]
        occ = x["occupation"]["value"].split("/")[-1]
        p = people.setdefault((qid, death), {"names": set(), "births": set(), "occupations": set()})
        p["names"].add(name); p["births"].add(birth); p["occupations"].add(occ)
    index = [(norm(r[3]+r[2]), norm(r[2]), norm(r[5]), tok(r[3]), r) for r in rows]
    qid_count = Counter(qid for qid, _ in people)
    stats = Counter()
    result = []
    def classify(candidates, year):
        return "rätt år" if any(r[1] == year for r in candidates) else "fel/saknat år" if candidates else "ingen match"
    for (qid, death), p in sorted(people.items()):
        name, birth = sorted(p["names"])[0], sorted(p["births"])[0]
        n, surname, first = norm(name), norm(name.split()[-1]), tok(" ".join(name.split()[:-1]))
        old, strict = [], []
        for full, sur, notes, firstname, r in index:
            surname_birth = surname == sur and birth == r[0] and birth != ""
            name_alias = n == full or (n in notes and len(n) > 6)
            if name_alias or surname_birth:
                old.append(r)
            conflict = bool(birth and r[0] and birth != r[0])
            if not conflict and (name_alias or (surname_birth and bool(first & firstname))):
                strict.append(r)
        a, b = classify(old, death), classify(strict, death)
        writer = "Q36180" in p["occupations"]
        for cohort in ["bred"] + (["writer"] if writer else []):
            stats[cohort, death, "V1", a] += 1
            stats[cohort, death, "strikt", b] += 1
        result.append({
            "QID": qid, "Dödsår": death, "Engelsk etikett": name,
            "Födelseår": birth, "Ingår i writer-urval": "ja" if writer else "nej",
            "Direkta yrkes-QID": ",".join(sorted(p["occupations"])),
            "V1 maskinstatus": a, "Striktare maskinstatus": b,
            "V1 möjliga Runeberg-rader": " ; ".join("|".join(r) for r in old),
            "Striktare möjliga Runeberg-rader": " ; ".join("|".join(r) for r in strict),
            "Flera födelsevärden": len(p["births"]) > 1, "Flera etiketter": len(p["names"]) > 1,
            "Wikidata-länk": "https://www.wikidata.org/wiki/"+qid,
            "Flera dödsår i urval": "ja" if qid_count[qid] > 1 else "nej",
        })
    result.sort(key=lambda x: (x["Dödsår"], x["Striktare maskinstatus"], x["Engelsk etikett"].casefold(), x["QID"]))
    counts = Counter(r[1] for r in rows)
    summary = []
    for year in range(1950,1966):
        d = str(year)
        row = {"Dödsår":year, "Runeberg alla poster":counts[d],
               "Fokusår":"ja" if year in FOCUS else "nej"}
        for cohort in ("writer", "bred"):
            n = sum(stats[cohort,d,"V1",s] for s in CATEGORIES)
            row[cohort+" antal"] = n
            for method in ("V1","strikt"):
                for status in CATEGORIES:
                    row[f"{cohort} {method} {status}"] = stats[cohort,d,method,status]
                row[f"{cohort} {method} överlapp %"] = round(100*stats[cohort,d,method,"rätt år"]/n,1) if n else ""
        summary.append(row)
    return result,summary

def write_csv(path, rows):
    if path.exists():
        raise FileExistsError(f"Will not overwrite: {path}")
    if not rows:
        raise ValueError("No rows to write")
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=";")
        writer.writeheader(); writer.writerows(rows)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a-lst",type=Path, help="Local authorized a.lst snapshot, otherwise downloads")
    parser.add_argument("--wikidata-json",type=Path, help="Local raw SPARQL JSON, otherwise queries QLever")
    parser.add_argument("--output-dir",type=Path,default=Path("ny_korning"))
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    raw=args.a_lst.read_bytes() if args.a_lst else download(A_URL)
    sha=hashlib.sha256(raw).hexdigest()
    rows=parse_register(raw)
    if sha!=EXPECTED_SHA:
        print("WARNING: a.lst differs from 2027-01-01 baseline; this is a NEW snapshot, not an exact reproduction.")
    raw_wd=args.wikidata_json.read_bytes() if args.wikidata_json else download(Q_URL+"?"+urlencode({"query":QUERY}),"application/sparql-results+json")
    wd=json.loads(raw_wd)["results"]["bindings"]
    machine, summary=machine_match(wd,rows)
    manifest={"a_lst_url":A_URL,"a_lst_sha256":sha,"a_lst_bytes":len(raw),"a_lst_rcs":raw.splitlines()[1].decode("latin1"),
              "a_lst_records":len(rows),"a_lst_no_death_year":sum(r[1]=="" for r in rows),"qlever_url":Q_URL,
              "sparql_sha256":hashlib.sha256(raw_wd).hexdigest(),"sparql_rows":len(wd),
              "unique_qid_year":len(machine),"unique_qid":len({r["QID"] for r in machine})}
    write_csv(args.output_dir/"maskinell_granskningsko.csv",machine)
    write_csv(args.output_dir/"arsjamforelse.csv",summary)
    manifest_path=args.output_dir/"snapshot.json"
    if manifest_path.exists(): raise FileExistsError(f"Will not overwrite: {manifest_path}")
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
