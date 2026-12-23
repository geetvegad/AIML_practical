app([], L, L).
app([H|T], L, [H|R]) :- app(T, L, R).
rev([], []).
rev([H|T], R) :- rev(T, RT), app(RT, [H], R).
mem(X, [X|_]).
mem(X, [_|T]) :- mem(X, T).
len([], 0).
len([_|T], N) :- len(T, M), N is M+1.

run :- app([1,2,3], [4,5], A), format("Append: ~w~n", [A]),
       rev(A, R), format("Reverse: ~w~n", [R]),
       (mem(3, A) -> writeln('3 is a member') ; writeln('3 not found')),
       len(A, N), format("Length: ~w~n", [N]).
