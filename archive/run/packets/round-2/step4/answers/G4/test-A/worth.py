# When does a look pay? One answer. p: chance it falls short; hit: look names the matter; false: flags something that isn't a fault;
# keep: a named fault gets repaired; harm: a false finding spoils a sound answer. Money per saved bad answer, and net bad answers per 100.
for name,p,hit,fa,cost in (('any finding, this test',.16,.46,.63,.035),('if half of those flags were real',.16,.46,.31,.035),('only contradicted by the record',.16,.25,.10,.035),('late or risky work',.45,.46,.31,.035)):
    for keep,harm in ((.7,.03),(.7,.15)):
        saved=100*p*hit*keep;spoilt=100*(1-p)*fa*harm
        print(f"{name:34s} harm {harm:.2f}: repaired {saved:4.1f} spoilt {spoilt:4.1f} net {saved-spoilt:5.1f} per 100; $ per net repair {100*cost/(saved-spoilt) if saved>spoilt else float('inf'):.2f}; false alarms per hit {(1-p)*fa/(p*hit):.1f}")
