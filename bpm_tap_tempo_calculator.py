"""BPM tap tempo calculator."""
import statistics
def bpm_from_taps(taps):
    intervals=[b-a for a,b in zip(taps,taps[1:]) if b>a]
    med=statistics.median(intervals)
    kept=[i for i in intervals if abs(i-med)<=0.25*med] or intervals
    bpm=60/statistics.mean(kept)
    return {"bpm":round(bpm,1),"taps":len(taps),"kept_intervals":len(kept),
            "stability_pct":round(100*(1-statistics.pstdev(kept)/statistics.mean(kept)),1) if len(kept)>1 else 100.0}
def subdivisions(bpm):
    return {name:round(bpm*mult,1) for name,mult in [("whole",0.25),("half",0.5),("quarter",1),("eighth",2),("sixteenth",4)]}
def demo():
    taps=[0,0.5,1.0,1.51,2.0,3.2,3.7,4.2]
    result=bpm_from_taps(taps); print(result); print("Subdivisions:",subdivisions(result["bpm"]))
    print("128 BPM beat seconds:",round(60/128,3))
if __name__=="__main__": demo()
