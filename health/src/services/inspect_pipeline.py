import joblib

pipeline = joblib.load("pipeline.joblib")
print("Type pipeline:", type(pipeline))
print("Steps:", pipeline.steps if hasattr(pipeline, 'steps') else "pas de steps")

# Si c'est un ColumnTransformer directement
if hasattr(pipeline, 'feature_names_in_'):
    print("Features attendues:", pipeline.feature_names_in_)
if hasattr(pipeline, 'transformers_'):
    for name, trans, cols in pipeline.transformers_:
        print(f"  Transformer '{name}': colonnes = {cols}")