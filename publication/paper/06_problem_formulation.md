## 5. Problem Formulation

Let a software repository $R = (F, E_{\text{static}}, C)$ consist of a set of source files $F = \{f_1, f_2, \dots, f_N\}$, a static AST dependency edge set $E_{\text{static}} \subseteq F \times F$, and a historical commit sequence $C = (c_1, c_2, \dots, c_M)$ ordered monotonically by timestamp $t(c_1) \le t(c_2) \le \dots \le t(c_M)$.

Given a query file $q \in F$ modified in a target evaluation commit $c_{\text{test}} \in C$, the change-impact prediction task is to produce a ranked list $R(q) = (f_{(1)}, f_{(2)}, \dots, f_{(K)})$ of candidate files from $F \setminus \{q\}$ maximizing ranking quality relative to the ground-truth target set $T(q) = \text{files}(c_{\text{test}}) \setminus \{q\}$.
