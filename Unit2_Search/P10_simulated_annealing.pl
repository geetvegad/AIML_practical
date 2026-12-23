% Local maximum at x=2, global maximum at x=8
val(0,3). val(1,6). val(2,8). val(3,5). val(4,3). val(5,6).
val(6,9). val(7,12). val(8,15). val(9,10). val(10,4).

hill(X, R) :- val(X,V), findall(W-N, (member(D,[-1,1]), N is X+D, val(N,W), W > V), L),
    ( max_member(_-B, L) -> hill(B, R) ; R = X ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, R) :-
    random_member(D, [-1,1]), N0 is X+D, N is max(0, min(10, N0)),
    val(X,V), val(N,W), Delta is W-V,
    ( (Delta > 0 ; random_float < exp(Delta/T)) -> Next = N ; Next = X ),
    val(Next,NV), val(Best,BV), (NV > BV -> B2 = Next ; B2 = Best),
    T2 is T*0.99, anneal(Next, T2, B2, R).

run :- set_random(seed(7)),
    hill(0, H), val(H,HV), format("Hill climbing stops at x=~w value=~w~n", [H,HV]),
    anneal(0, 100.0, 0, S), val(S,SV), format("Simulated annealing best x=~w value=~w~n", [S,SV]).
