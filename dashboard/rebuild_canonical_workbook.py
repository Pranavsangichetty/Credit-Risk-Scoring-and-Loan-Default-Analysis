"""Repackage Tableau workbook with canonical 800/200 data; no Tableau runtime required."""
import argparse, csv, io, json, zipfile, hashlib
from pathlib import Path

def read_csv(s):
    return list(csv.DictReader(io.StringIO(s)))
def csv_bytes(rows):
    f=io.StringIO(newline="")
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
    return f.getvalue().encode()
def require(condition, message):
    if not condition: raise ValueError(message)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    require(a.input.resolve()!=a.output.resolve(),"Use a separate output workbook")
    root=a.root
    j=json.loads((root/"outputs/final_evaluation_metrics.json").read_text())
    require(j["split"]["development_rows"]==800 and j["split"]["holdout_rows"]==200,"Wrong protocol")
    raw=root/"german_credit_data.csv"
    require(hashlib.sha256(raw.read_bytes()).hexdigest()==j["dataset"]["sha256"],"Raw dataset hash mismatch")
    rawrows=read_csv(raw.read_text())
    oof=read_csv((root/"outputs/development_oof_threshold_analysis.csv").read_text())
    pred=read_csv((root/"outputs/final_holdout_predictions.csv").read_text())
    models=j["models"]
    bymodel={m:{int(r["row_index"]):r for r in pred if r["model"]==m} for m in models}
    require(len(pred)==400 and all(len(v)==200 for v in bymodel.values()),"Holdout cardinality")
    require(set(bymodel["Random Forest"])==set(bymodel["Logistic Regression"]),"Model holdout mismatch")
    for m, records in bymodel.items():
        for threshold,key in [(0.5,"metrics_at_0_50"),(models[m]["threshold_selection"]["selected_threshold"],"metrics_at_development_selected_threshold")]:
            counts=dict(tn=0,fp=0,fn=0,tp=0)
            for i,r in records.items():
                y=int(r["actual_bad_1"]); q=int(float(r["probability_bad"])>=threshold)
                require(y==int(rawrows[i]["Risk"]=="bad"),"Raw label mismatch")
                counts[("tn","fp","fn","tp")[2*y+q]]+=1
            require(all(counts[k]==models[m]["holdout"][key][k] for k in counts),"Confusion mismatch")
    comparison=[]
    for m,v in models.items():
        cv=v["development_cv"]; h=v["holdout"]; d=h["metrics_at_0_50"]
        o=next(r for r in oof if r["model"]==m and float(r["threshold"])==0.5)
        for label,c,b in [
            ("1) ROC-AUC",cv["roc_auc"]["mean"],h["roc_auc"]),
            ("2) PR-AUC",cv["pr_auc"]["mean"],h["pr_auc_average_precision"]),
            ("3) Bad precision @0.5",o["bad_precision"],d["bad_precision"]),
            ("4) Bad recall @0.5",o["bad_recall"],d["bad_recall"]),
            ("5) Bad F1 @0.5",cv["bad_f1"]["mean"],d["bad_f1"]),
            ("6) Balanced accuracy @0.5",cv["balanced_accuracy"]["mean"],d["balanced_accuracy"])]:
            comparison.append({"Model":m,"Metric":label,"CV Value":c,"Holdout Value":b})
    threshold=[{"Model":r["model"],"Threshold":r["threshold"],"Measure":label,"Value":r[k]} for r in oof for label,k in [("Bad precision","bad_precision"),("Bad recall","bad_recall"),("Bad F1","bad_f1")]]
    with zipfile.ZipFile(a.input) as z:
        files={n:z.read(n) for n in z.namelist()}
    def locate(suffix):
        matches=[n for n in files if n.endswith(suffix)]
        require(len(matches)==1,"Expected one "+suffix)
        return matches[0]
    cp=locate("customer_risk_scores.csv")
    rows=read_csv(files[cp].decode("utf-8-sig"))
    require(len(rows)==len(rawrows)==1000,"Portfolio cardinality")
    require(len({r["Customer ID"] for r in rows})==1000,"Duplicate customer ID")
    for r in rows:
        i=int(r["Customer ID"])-1
        require(0<=i<1000,"Customer ID range")
        for k in ["Age","Sex","Job","Housing","Credit amount","Duration","Purpose","Risk"]:
            require(r[k]==rawrows[i][k],"Portfolio row mismatch: "+str(i)+" "+k)
        for k in ["Saving accounts","Checking account"]:
            require(r[k]==(rawrows[i][k] or "Missing"),"Missing-category mismatch")
        rf=bymodel["Random Forest"].get(i); lr=bymodel["Logistic Regression"].get(i)
        if rf:
            q=float(rf["probability_bad"])
            r.update({"RF Prob Bad":rf["probability_bad"],"LR Prob Bad":lr["probability_bad"],"RF Predicted Bad":rf["predicted_bad_at_0_50"],"Model Risk Band":"1) Low (<0.30)" if q<.30 else "2) Medium (0.30-0.50)" if q<.50 else "3) High (>=0.50)"})
        else:
            r.update({"RF Prob Bad":"","LR Prob Bad":"","RF Predicted Bad":"","Model Risk Band":"4) Development - not scored"})
    files[cp]=csv_bytes(rows)
    files[locate("model_comparison.csv")]=csv_bytes(comparison)
    files[locate("threshold_analysis.csv")]=csv_bytes(threshold)
    # Keep XML identifiers intact; update visible formatted text only where exact text is present.
    import xml.etree.ElementTree as ET
    twb=locate(".twb")
    xml=files[twb].decode("utf-8")
    # Preserve original XML byte layout; add no untested schema elements.
    ET.fromstring(xml)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(a.output,"w",zipfile.ZIP_DEFLATED) as z:
        for n,b in files.items(): z.writestr(n,b)
    print("PASS: canonical confusion counts, raw row alignment, 1000 portfolio rows, 200 scored holdout rows, 12 comparison rows, "+str(len(threshold))+" OOF threshold rows.")
    print("IMPORTANT: Tableau titles/legends and live filters must be reviewed; 800 development rows are explicitly unscored. CV precision/recall are pooled OOF, other CV metrics are fold means.")
if __name__=="__main__": main()
