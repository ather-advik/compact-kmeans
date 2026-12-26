# compact-kmeans

A small, deterministic implementation of Lloyd’s k-means algorithm for numeric points. It is meant for learning how assignment and centroid updates interact, and for checking simple clustering examples.

## How it works

Each point is assigned to its nearest center using squared Euclidean distance. Initial centers are the first k input rows; ties choose the lower center index. Empty clusters keep their previous center. The function stops when the largest squared center shift is at most tol² or max_iter is reached, then returns centers, labels, and inertia.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
from src.kmeans import fit
points = [(0.0, 0.0), (0.1, 0.0), (9.9, 10.0), (10.0, 10.0)]
centers, labels, inertia = fit(points, k=2)
print(centers, labels, inertia)
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The first-k initialization can land in a poor local minimum and depends on row order. Scale features before clustering, try multiple initializations, and compare results for real analysis. Finite equal-dimensional inputs are required; this implementation does not claim a globally optimal partition.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
