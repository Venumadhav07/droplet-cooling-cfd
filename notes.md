20 Dec
- Worked: OpenFOAM v2406 + pitzDaily, repo + README
- Blocked: gh CLI login in WSL → used website
- Fix next week: token login on 24 Dec

## 23 Dec 2026 - Mesh v1 (O-grid, uniform)
- blockMesh: 12 blocks, 7200 cells, checkMesh: Mesh OK
- Non-orthogonality (max 43.3, limit 70): ...
- Skewness (max 1.18, limit 4): ...
- Aspect ratio (max 3.3, limit 1000): ...
- Weakness: no wall refinement, size jump at the square
- Next: first cell height for y+ = 1
