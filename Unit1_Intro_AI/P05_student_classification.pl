marks(geet, 92). marks(aman, 65). marks(riya, 28). marks(neha, 81). marks(ravi, 35).
grade(S, topper)  :- marks(S, M), M >= 80.
grade(S, average) :- marks(S, M), M >= 33, M < 80.
grade(S, fail)    :- marks(S, M), M < 33.

run :- forall(grade(S, G), format("~w -> ~w~n", [S, G])).
