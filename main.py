from __future__ import annotations
import argparse,csv,json,math
from collections import defaultdict
from ai_client import complete
def plan(rows: list[dict]) -> list[dict]:
 groups=defaultdict(list)
 for row in rows: groups[row["sku"]].append(row)
 out=[]
 for sku,items in sorted(groups.items()):
  daily=[max(0,float(x["quantity_sold"])) for x in items]; avg=sum(daily)/len(daily) if daily else 0
  last=items[-1]; stock=float(last["current_stock"]); lead=max(0,int(last["lead_time_days"])); cover=max(lead,int(last["target_cover_days"]))
  safety=avg*math.sqrt(max(lead,1)); reorder=max(0,math.ceil(avg*lead+safety+avg*max(0,cover-lead)-stock))
  out.append({"sku":sku,"average_daily_sales":round(avg,2),"current_stock":stock,"lead_time_days":lead,"estimated_lead_time_demand":round(avg*lead,2),"safety_stock_estimate":round(safety,2),"recommended_reorder_quantity":reorder,"stockout_risk":"high" if stock<avg*lead else "watch" if stock<avg*(lead+3) else "low"})
 return out
def ai_explain(rows,recommendations):
 return complete("Explain this simple inventory forecast to a small retailer. Highlight which SKUs may need reorder, state that forecast is based on moving averages, and list missing context.\n\nINPUT SALES:\n"+json.dumps(rows)+"\n\nRECOMMENDATIONS:\n"+json.dumps(recommendations),"You are an inventory planning assistant. Do not claim certainty about future demand.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); q=s.add_parser("plan"); q.add_argument("file"); q.add_argument("--ai",action="store_true"); a=p.parse_args()
 with open(a.file,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
 result=plan(rows); print(ai_explain(rows,result) if a.ai else json.dumps(result,indent=2))
if __name__=="__main__":main()
