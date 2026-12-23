edge(s,a,4). edge(s,b,3). edge(a,c,2). edge(b,c,6). edge(b,d,5). edge(c,g,5). edge(d,g,2).
h(s,9). h(a,6). h(b,6). h(c,4). h(d,2). h(g,0).

greedy([_-[G|P]|_], G, _, Path) :- !, reverse([G|P], Path).
greedy([_-[N|P]|Open], G, Seen, Path) :-
    findall(H-[M,N|P], (edge(N,M,_), \+ memberchk(M,Seen), h(M,H)), New),
    findall(M, member(_-[M|_], New), Ms), append(Seen, Ms, Seen2),
    append(Open, New, All), keysort(All, Sorted),
    greedy(Sorted, G, Seen2, Path).

run :- greedy([9-[s]], g, [s], P), format("Greedy path: ~w~n", [P]).
