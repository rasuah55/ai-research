"""Where does 'revise it again' end up?  Each pass turns wrong into right with chance f and right into wrong with chance b.
Then accuracy after t passes = e + (a0-e)*(1-f-b)^t with end point e = f/(f+b): a contraction whose fixed point ignores the start."""
def after(a,f,b,t):
    for _ in range(t): a=a*(1-b)+(1-a)*f
    return a
print("A. No check. start f b | after 1 2 3 10 passes | end point")
for a,f,b in ((.75,.1,.1),(.75,.2,.05),(.75,.1,.02),(.9,.2,.05),(.5,.2,.05)):
    print(a,f,b,"|"," ".join(f"{after(a,f,b,t):.3f}" for t in (1,2,3,10)),f"| {f/(f+b):.3f}")
print("\nB. Same, but only answers the check rejects are revised (fa: accepts wrong, fr: rejects right; fresh mistakes each pass)")
for a,f,b in ((.75,.1,.1),(.9,.2,.05)):
  for fa,fr in ((0,0),(.2,.1),(.5,.3),(.5,.5)):
    F,B=f*(1-fa),b*fr
    print(a,f,b,"fa",fa,"fr",fr,"|"," ".join(f"{after(a,F,B,t):.3f}" for t in (1,2,3,10)),f"| {F/(F+B):.3f}")
