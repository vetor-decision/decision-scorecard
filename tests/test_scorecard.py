import sys;sys.path.insert(0,'src')
from scorecard import evaluate,VARS
def test_scale(): assert evaluate({k:9 for k in VARS})['verdict']=='scale'
def test_kill(): assert 'kill' in evaluate({})['verdict']
