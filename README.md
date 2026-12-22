# Decision Scorecard

**Decide with variables and a kill date, not with enthusiasm.**

Open scorecard by [VETOR](https://github.com/vetor-decision), created by [Camillo Dantas](https://camillodantas.com).

## Use now
```bash
python3 src/scorecard.py '{"demand":8,"margin":7,"evidence":6,"speed_to_cash":8}'
```
8 weighted variables (demand, margin, distribution, moat, speed to cash, inverse risk, evidence, reversibility) → score, verdict (scale / pilot with kill date / kill or redesign) and the 3 weakest variables to fix first.

## Why it exists
VETOR is a decision system with 47 variables and registered predictions. This open lite scorecard is its executable core: prediction first, evidence after, no outcome promised. MIT.
