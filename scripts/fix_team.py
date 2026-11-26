import json
import pandas as pd
P='public/data/seahawks-2026.json'
d=json.load(open(P))
df=pd.read_csv(d['meta']['sources'][2],low_memory=False)
g=df[(df.season_type=='REG')&((df.home_team=='SEA')|(df.away_team=='SEA'))]
s=g[g.defteam=='SEA']
o=s[s.play_type.isin(['pass','run','qb_kneel','qb_spike'])&(s.two_point_attempt!=1)]
f=g.groupby('week').first()
pts=f.away_score.where(f.home_team=='SEA',f.home_score)
yds=o.groupby('week').yards_gained.sum()
c=s.third_down_converted.sum()
x=s.third_down_failed.sum()
t=d['team']
t['games']=len(pts)
t['opp_points_per_game']=round(float(pts.mean()),2)
t['opp_yards_per_game']=round(float(yds.mean()),2)
t['third_down_rate']=round(float(x/(c+x)),4)
t['turnovers']=int(o.interception.sum()+o.fumble_lost.sum())
for w in d['weekly']:
    w['opp_points']=int(pts[w['week']])
    w['opp_yards']=int(yds[w['week']])
json.dump(d,open(P,'w'),indent=2)
print(t)
for w in d['weekly']: print(w)
