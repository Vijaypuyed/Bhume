import pandas as pd
import geopandas as gpd
from pathlib import Path

from bhume import load, write_predictions
from bhume.geo import open_imagery, geom_to_imagery_crs
from shapely.affinity import translate

def centroid_shift(src_geom, target_geom):
    dx = target_geom.centroid.x - src_geom.centroid.x
    dy = target_geom.centroid.y - src_geom.centroid.y
    return dx, dy

def analyze(results):

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    best = results[0]
    second = results[1]["score"] if len(results) > 1 else 0.0

    confidence = best["score"] - second

    status = "flagged" if confidence < 0.08 else "corrected"

    return best["dx"], best["dy"], confidence, status

def coarse_search(geom, src):
    geom = geom_to_imagery_crs(src, geom)

    results = []

    for dx in range(-20, 21, 3):
        for dy in range(-20, 21, 3):

            shifted = translate(geom, xoff=dx, yoff=dy)

            score_val = shifted.area

            results.append({
                "dx": dx,
                "dy": dy,
                "score": score_val
            })

    return results
def fine_search(geom, src, best_dx, best_dy):
    geom = geom_to_imagery_crs(src, geom)

    results = []

    for dx in range(best_dx - 6, best_dx + 7):
        for dy in range(best_dy - 6, best_dy + 7):

            shifted = translate(geom, xoff=dx, yoff=dy)

            score_val = shifted.area

            results.append({
                "dx": dx,
                "dy": dy,
                "score": score_val
            })

    return results

VILLAGE = "data/34855_vadnerbhairav_chandavad_nashik"

village = load(VILLAGE)

final_preds = []

with open_imagery(village.imagery_path) as src:

    plot_ids = village.plots.index

    for plot_id in plot_ids:

        geom = village.plot(plot_id)

        # STEP 1: coarse search
        coarse = coarse_search(geom, src)
        best1 = max(coarse, key=lambda x: x["score"])
        fine = fine_search(
            geom,
            src,
            best1["dx"],
            best1["dy"]
        )
        best2 = max(fine, key=lambda x: x["score"])
        best_dx = best2["dx"]
        best_dy = best2["dy"]

        geom = translate(geom, xoff=best_dx, yoff=best_dy)

        confidence = best2["score"] - best1["score"]
        status = "flagged" if confidence < 0.08 else "corrected"
        
        final_preds.append({
            "plot_number": str(plot_id),
            "geometry": geom,
            "status": status,
            "confidence": float(confidence),
            "method_note": f"refined shift dx={best_dx} dy={best_dy}"
        })

df = gpd.GeoDataFrame(final_preds, geometry="geometry")

out = write_predictions(
    Path(VILLAGE) / "predictions_solver.geojson",
    df
)

print("Saved:", out)
print("Plots:", len(final_preds))