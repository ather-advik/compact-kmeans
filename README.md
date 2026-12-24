# compact-kmeans
A minimal deterministic Lloyd k-means implementation for small numeric datasets. It validates finite, equal-dimension vectors, uses deterministic tie-breaking, retains an old center when a cluster empties, and returns centers, labels and inertia.

Run `python -m unittest discover -s tests -v` from the repository root. Initialization uses the first k rows; this is intentionally simple and can converge poorly. Scale features and compare multiple initializations for real analysis. No claim of globally optimal clustering is made. Experimental educational implementation; AI assistance was used.

From the repository root in PowerShell, run:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

Import the project-specific `solve` function from the package named in its source folder. The test file contains the verified reference input and expected result.
