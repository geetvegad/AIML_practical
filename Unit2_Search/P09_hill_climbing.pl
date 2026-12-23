f(X, Y) :- Y is -(X-7)*(X-7) + 50.
climb(X, Best) :-
    A is X-1, B is X+1, f(X,V), f(A,VA), f(B,VB),
    format("x=~w value=~w~n", [X, V]),
    ( VA > V, VA >= VB -> climb(A, Best)
    ; VB > V -> climb(B, Best)
    ; Best = X ).

run :- climb(0, X), f(X, V), format("Maximum at x=~w, value=~w~n", [X, V]).
