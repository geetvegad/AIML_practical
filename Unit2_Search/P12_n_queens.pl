queens(N, Qs) :- numlist(1, N, Rows), place(Rows, [], Qs).
place([], Qs, Qs).
place(Rows, Placed, Qs) :- select(Q, Rows, Rest), safe(Q, Placed, 1), place(Rest, [Q|Placed], Qs).
safe(_, [], _).
safe(Q, [H|T], D) :- abs(Q-H) =\= D, D1 is D+1, safe(Q, T, D1).
board(Qs) :- length(Qs, N), forall(member(Q, Qs),
    (forall(between(1,N,C), (C =:= Q -> write('Q ') ; write('. '))), nl)).

run :- queens(8, Qs), !, format("Solution: ~w~n", [Qs]), board(Qs),
       findall(S, queens(8,S), All), length(All, K), format("Total solutions: ~w~n", [K]).
