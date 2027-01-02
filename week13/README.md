# Week 13: Lazy Evaluation

Part V · Programs as Data

- **Lecture notes:** [Week 13 Lecture Notes — Lazy Evaluation](lectures/week13_lecture.md)
- **Examples:** [examples/](examples/) — `approximations.py`, `infinite_streams.py`, `primes.py`, `promises.py`, `streams.py`, `streams_and_generators.py`, `thunks.py`, `two_views_of_time.py`; they import [`sicp.py`](../sicp.py), the library of the course, from a copy in the same folder
- **Practice:** [20 problems](practice/README.md)
- **Lab:** to be announced
- **Examination:** none this week

**Focus:** thunks and the moment at which an expression is evaluated, functions that choose which of their operands to evaluate, promises (a thunk that computes once), streams as a first item and a promised rest (`stream`, `stream_first`, `stream_rest`, `empty_stream`), taking, mapping, and filtering streams, streams without end and streams that are defined by themselves (the integers, the Fibonacci numbers, the primes), the sieve of Eratosthenes, a computation as a stream of approximations, two views of time (an object with state and a stream of states, and the orders in which the steps of two activities on a shared object can happen), and lists, generators, and streams side by side.

**Reading:** *SICP* 3.5.1–3.5.3, 3.5.5, and 3.4.1; *Composing Programs*, second edition, 4.2.10.
