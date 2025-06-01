import pickle
from contextlib import asynccontextmanager
from typing import Dict, Any

import torch
import uvicorn
from fastapi import FastAPI
from loguru import logger
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

model = None  # Globales Modell
device = None
ground_truth_embeddings_cache: dict = dict()


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model, device, ground_truth_embeddings_cache
    with open("ground_truth_embeddings.pickle", "rb") as f:
        ground_truth_embeddings_cache = pickle.load(f)

    if torch.cuda.is_available():
        dev = "cuda:0"
    else:
        dev = "cpu"

    device = torch.device(dev)

    logger.info(f"Using device: {device}")

    logger.info("Loading SentenceTransformer-Model ...")
    model = SentenceTransformer("Linq-AI-Research/Linq-Embed-Mistral").to(device)
    logger.info("Model loaded.")
    yield

    logger.info("Server shutdown.")


app = FastAPI(lifespan=lifespan)


class SimilarityRequest(BaseModel):
    output: str
    config: Dict[str, Any]


@app.post("/similarity")
async def compute_similarity(req: SimilarityRequest):
    global model

    output = req.output
    config = req.config

    if not config:
        return {"error": "No config provided"}

    threshold: float = config.get("threshold", 0.6)
    ground_truth: str = config.get("groundTruth")

    if not ground_truth:
        return {"error": "No groundTruth provided"}

    if ground_truth.startswith("file://"):
        file_name = ground_truth[len("file://"):]
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                ground_truth = f.read()
        except Exception as e:
            return {"error": f"Failed to read file: {str(e)}"}

    logger.info(f"Comparing:\n{output=}\nwith\n{ground_truth=}")

    output_embeddings = model.encode(output)

    if ground_truth not in ground_truth_embeddings_cache:
        ground_truth_embeddings_cache[ground_truth] = model.encode(ground_truth)
        with open("ground_truth_embeddings.pickle", "wb") as f:
            pickle.dump(ground_truth_embeddings_cache, f)
            logger.info("Cache updated. (new ground truth embeddings)")

    ground_truth_embeddings = ground_truth_embeddings_cache[ground_truth]

    similarity = model.similarity(output_embeddings, ground_truth_embeddings)
    sim_score = similarity.tolist()[0][0]

    return {"similarity": sim_score, "threshold": threshold, "passed": sim_score >= threshold}


def main():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
