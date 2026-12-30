"""Record schema for rest-collateral.

Three evidence shapes, matching the exported inputs:
  FlipItemRow        per-item, identity known, OCR per item
  CollateralRow      aggregate per benchmark, n known, identity unknown
  ControlRecord      intervention effect with validity label

Placeholder zeros in source files are never values here. Absent
measurements carry status="not_measured" and value=None.
"""
from dataclasses import dataclass, field, asdict
from typing import Optional

MODELS = {"rest_7b": "mlp_out18", "rest_3b": "mlp_out27"}
SPLIT_ROLES = {"discovery", "heldout_eval", "collateral", "post_hoc"}
STATUSES = {"measured", "not_measured", "invalid_inconclusive"}
OCR_MIN_RECALL = 0.9

@dataclass
class FlipItemRow:
    item_id: str
    item_hash: str
    source_benchmark: str
    consistency_label: str
    model: str
    site: str
    split_role: str
    gold: str
    text_pred: Optional[str]
    image_pred: Optional[str]
    ocr_recall: Optional[float]
    ocr_survived: Optional[bool]
    ocr_cer: Optional[float] = None          # not in source: stays None
    prompt_template_hash: Optional[str] = None
    selection_rule: str = "flip_from_candidates"
    seed: Optional[int] = None

    def validate(self):
        assert self.model in MODELS, self.model
        assert self.site == MODELS[self.model], (self.model, self.site)
        assert self.split_role in SPLIT_ROLES, self.split_role
        assert self.consistency_label in {"flip", "consistent", "one_modality_correct"}
        assert len(self.item_hash) == 64, "item_hash must be sha256 hex"
        if self.ocr_survived:
            assert self.ocr_recall is not None and self.ocr_recall >= OCR_MIN_RECALL
        return self

@dataclass
class CollateralRow:
    model: str
    site: str
    benchmark: str
    condition: str                 # baseline, top5, random, ...
    n_items: int
    image_acc: Optional[float]
    text_acc: Optional[float]
    rer: Optional[float]
    ocr_status: str = "not_measured"       # source ocr=0.0 is a placeholder
    item_identity: str = "unknown"         # selection rule unrecorded
    text_scoring_caveat: bool = True       # text acc << image acc in source
    status: str = "measured"

    def validate(self):
        assert self.model in MODELS and self.site == MODELS[self.model]
        assert self.benchmark in {"mmlu", "arc", "gsm_symbolic", "soebench", "consistent_gsm"}
        assert self.n_items > 0 or self.status == "not_measured", "denominator required"
        assert self.status in STATUSES
        if self.status == "not_measured":
            assert self.image_acc is None, "not_measured must not carry a value"
        return self

@dataclass
class ControlRecord:
    model: str
    site: str
    control: str                   # set_top, wrong_item, sign_flip, ...
    features: list
    n_items: int
    mean_delta: Optional[float]
    t_stat: Optional[float]
    status: str = "measured"
    note: str = ""

    def validate(self):
        assert self.model in MODELS and self.site == MODELS[self.model]
        assert self.n_items > 0
        assert self.status in STATUSES
        if self.status == "measured":
            assert self.mean_delta is not None
        return self

def to_dict(row):
    return asdict(row)
