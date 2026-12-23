edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,g,12). edge(b,c,2). edge(c,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(g,0).

astar([_-G0-[Goal|P]|_], Goal, _, Path, G0) :- !, reverse([Goal|P], Path).
astar([_-G0-[N|P]|Open], Goal, Closed, Path, Cost) :-
    findall(F-G-[M,N|P],
        (edge(N,M,C), \+ memberchk(M,Closed), \+ memberchk(M,[N|P]), G is G0+C, h(M,H), F is G+H),
        New),
    append(Open, New, All), msort(All, Sorted),
    ( memberchk(N, Closed) -> astar(Open, Goal, Closed, Path, Cost)
    ; astar(Sorted, Goal, [N|Closed], Path, Cost) ).

run :- astar([7-0-[s]], g, [], P, C), format("Optimal path: ~w, cost = ~w~n", [P, C]).
