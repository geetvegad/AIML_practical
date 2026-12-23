edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,f). edge(e,f). edge(f,g).
link(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs([[Goal|Path]|_], Goal, _, P) :- !, reverse([Goal|Path], P).
bfs([[Node|Path]|Queue], Goal, Visited, P) :-
    findall(N, (link(Node, N), \+ memberchk(N, Visited)), Ns0),
    sort(Ns0, Ns),
    findall([N,Node|Path], member(N, Ns), New),
    append(Queue, New, Q2),
    append(Visited, Ns, V2),
    bfs(Q2, Goal, V2, P).
shortest(S, G, P) :- bfs([[S]], G, [S], P).

run :- shortest(a, g, P), format("Shortest path a->g: ~w~n", [P]).
