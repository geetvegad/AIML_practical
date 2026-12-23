% Student-Course Knowledge Base
student(geet). student(aman). student(riya).
course(ai). course(python). course(dbms).
enrolled(geet, ai). enrolled(geet, python). enrolled(aman, ai). enrolled(riya, dbms).
classmates(X, Y, C) :- enrolled(X, C), enrolled(Y, C), X @< Y.

run :- forall(enrolled(S, C), format("~w is enrolled in ~w~n", [S, C])),
       forall(classmates(X, Y, C), format("Classmates in ~w: ~w, ~w~n", [C, X, Y])).
