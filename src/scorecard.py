"""Decision scorecard: weighted variables, kill/scale verdict. By Camillo Dantas / VETOR."""
VARS={"demand":15,"margin":15,"distribution":12,"moat":10,"speed_to_cash":13,"risk_inverse":10,"evidence":15,"reversibility":10}
def evaluate(scores):
    total=sum(VARS.values()); got=sum(VARS[k]*min(max(scores.get(k,0),0),10)/10 for k in VARS)
    pct=round(100*got/total,1)
    verdict="scale" if pct>=70 else "pilot with kill date" if pct>=45 else "kill or redesign"
    weakest=sorted(VARS,key=lambda k:scores.get(k,0))[:3]
    return {"score":pct,"verdict":verdict,"weakest":weakest}
if __name__=="__main__":
    import json,sys;print(json.dumps(evaluate(json.loads(sys.argv[1]) if len(sys.argv)>1 else {}),indent=2))
