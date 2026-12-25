"""History, dimension D8 (sysgraph/process/CHARTER.md §7): which files change together in git. One edge per pair of
file nodes that at least MIN_COMMITS small commits changed together, stored once with src < dst. A commit that
touches more than MAX_FILES file nodes says little about any pair, so it creates no pair (members of sets are not
file nodes); attr `commits` then counts every commit that changed both files, the large ones included.

Python 3.11, standard library only. Imported by build.py.
"""
import collections
import itertools

from sg_base import Graph, git

MAX_FILES, MIN_COMMITS = 25, 2


def load(g: Graph):
    log = git("log", "--no-merges", "--no-renames", "--name-only", "--format=%x01%h")
    commits = [sorted({p for p in chunk.splitlines()[1:] if p and "file:" + p in g.nodes}) for chunk in log.split("\x01")[1:]]
    small = collections.Counter()
    for files in commits:
        if 1 < len(files) <= MAX_FILES:
            small.update(itertools.combinations(files, 2))
    kept = {pair: n for pair, n in small.items() if n >= MIN_COMMITS}
    total = collections.Counter(kept)
    for files in commits:
        if len(files) > MAX_FILES:
            total.update(pair for pair in itertools.combinations(files, 2) if pair in kept)
    for (a, b), n in sorted(total.items()):
        g.edge("file:" + a, "cochanges", "file:" + b, attrs={"commits": n, "small_commits": kept[(a, b)]})
    used, bulky = sum(1 < len(f) <= MAX_FILES for f in commits), sum(len(f) > MAX_FILES for f in commits)
    g.notes["history"] = ["commits read (`git log --no-merges`): %d" % len(commits),
                          "commits that changed 2 to %d file nodes (they create pairs): %d; more than %d (they only add to the count of a pair): %d" % (MAX_FILES, used, MAX_FILES, bulky),
                          "pairs changed together in at least %d of the small commits (the `cochanges` edges): %d of %d pairs seen" % (MIN_COMMITS, len(kept), len(small))]
