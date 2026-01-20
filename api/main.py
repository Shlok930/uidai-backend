from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from core.data_layer.loader import AadhaarDataLoader
from core.feature_layer.features import FeatureLayer
from core.pattern_engine.trend import TrendEngine
from core.pattern_engine.anomaly import AnomalyEngine
from core.insight_layer.insight_engine import InsightEngine
from core.decision_layer.action_engine import ActionEngine

app = FastAPI()

# 🔴 CORS — THIS IS THE MOST IMPORTANT PART
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

loader = AadhaarDataLoader()
insight_engine = InsightEngine()
action_engine = ActionEngine()


@app.get("/")
def health():
    return {"status": "Backend Running"}


@app.get("/analyze/{dataset}")
def analyze(dataset: str):
    try:
        df = loader.load(dataset)

        if df.empty:
            raise HTTPException(400, "Dataset is empty")

        if dataset == "enrolment":
            value_cols = ["age_0_5", "age_5_17", "age_18_greater"]
        elif dataset == "demographic_updates":
            value_cols = ["demo_age_5_17", "demo_age_17"]
        elif dataset == "biometric_updates":
            value_cols = ["bio_age_5_17", "bio_age_17"]
        else:
            raise HTTPException(400, "Unknown dataset")

        results = {}
        insights = []

        for col in value_cols:
            if col not in df.columns:
                continue

            dfx = FeatureLayer.build(df.copy(), col)
            dfx = TrendEngine.classify(dfx)
            dfx = AnomalyEngine.detect(dfx)

            results[col] = dfx.to_dict(orient="records")

            for _, row in dfx.iterrows():
                ins = insight_engine.generate(row, col)
                if ins:
                    ins["action"] = action_engine.recommend(ins)
                    insights.append(ins)

        return {
            "data": results,
            "insights": insights
        }

    except Exception as e:
        raise HTTPException(500, str(e))
