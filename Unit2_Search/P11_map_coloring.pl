color(red). color(green). color(blue).
neighbor(wa,nt). neighbor(wa,sa). neighbor(nt,sa). neighbor(nt,q). neighbor(sa,q).
neighbor(sa,nsw). neighbor(sa,v). neighbor(q,nsw). neighbor(nsw,v).

assign([], A, A).
assign([R|Rs], Acc, A) :- color(C), consistent(R, C, Acc), assign(Rs, [R-C|Acc], A).
consistent(R, C, Acc) :- \+ ((member(R2-C, Acc), (neighbor(R,R2) ; neighbor(R2,R)))).

run :- assign([wa,nt,sa,q,nsw,v,t], [], A), reverse(A, L),
       forall(member(R-C, L), format("~w = ~w~n", [R, C])).
