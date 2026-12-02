# spatial

Global Moran's I, LISA and Getis-Ord Gi* (plan §51-53), built on `libpysal` / `esda`
(`pip install -e ".[geo]"`).

Design notes:

- Use k-nearest-neighbour or distance-band weights. Queen contiguity leaves island
  municipalities with no neighbours.
- Apply FDR correction to LISA p-values.
- Indicators available only at province/HUC level (FIES, FLEMMS) create clustering by
  construction. Report Moran's I with and without them.
