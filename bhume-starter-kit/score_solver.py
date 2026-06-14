from bhume import load, score
from bhume.io import read_predictions

village = load("data/34855_vadnerbhairav_chandavad_nashik")

preds = read_predictions(
    "data/34855_vadnerbhairav_chandavad_nashik/predictions_solver.geojson"
)

print(score(preds, village))